"""
Visões e ViewSets do Módulo de Alertas (RF003, RS001, RS006)
"""
from rest_framework.views import APIView
from rest_framework.viewsets import ReadOnlyModelViewSet
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated

from nucleo.permissoes import PermissaoOrgaoResponsavel
from .modelos import Alerta
from .serializadores import SerializadorAlerta, SerializadorEmissaoAlerta
from .servicos import ServicoAlerta


class VisaoEmitirAlerta(APIView):
    """
    Endpoint para emissão oficial de alertas (RF003, RS001, Tópicos 1.2 e 2 da Ata).
    Restrito exclusivamente a operadores autenticados do Órgão Responsável com 2FA ativo.
    """
    permission_classes = [PermissaoOrgaoResponsavel]

    def post(self, request):
        serializador = SerializadorEmissaoAlerta(data=request.data)
        serializador.is_valid(raise_exception=True)

        servico = ServicoAlerta()
        resultado = servico.emitir_alerta(
            dados=serializador.validated_data,
            autor=request.user
        )

        dados_alerta = SerializadorAlerta(resultado['alerta']).data
        return Response({
            'sucesso': True,
            'mensagem': resultado['mensagem_sucesso'],
            'total_entregues': resultado['total_entregues_real'],
            'alerta': dados_alerta
        }, status=status.HTTP_201_CREATED)


class VisaoEncerrarAlerta(APIView):
    """
    Endpoint para encerramento de alerta ativo (RF003).
    """
    permission_classes = [PermissaoOrgaoResponsavel]

    def post(self, request, pk):
        servico = ServicoAlerta()
        alerta_encerrado = servico.encerrar_alerta(alerta_id=int(pk), autor=request.user)
        return Response(SerializadorAlerta(alerta_encerrado).data, status=status.HTTP_200_OK)


class VisaoAlertaAtivo(APIView):
    """
    Retorna o alerta ativo para a área onde o usuário morador reside (RF003, RNF03, RNF05).
    Se for operador do órgão, retorna o último alerta ativo geral emitido.
    """
    permission_classes = [IsAuthenticated]

    def get(self, request):
        usuario = request.user
        servico = ServicoAlerta()

        if usuario.perfil == 'morador':
            resultado = servico.obter_alerta_ativo_para_morador(usuario)
            if resultado['possui_alerta']:
                dados_alerta = SerializadorAlerta(resultado['alerta']).data
                return Response({
                    'ativo': True,
                    'alerta': dados_alerta,
                    'area_morador': resultado['morador_area']
                })
            return Response({
                'ativo': False,
                'alerta': None,
                'area_morador': resultado['morador_area']
            })

        # Para órgão responsável / administrador: busca se há algum alerta ativo global
        alerta_ativo = Alerta.objects.filter(situacao='Ativo').order_by('-data_hora_emissao').first()
        if alerta_ativo:
            return Response({
                'ativo': True,
                'alerta': SerializadorAlerta(alerta_ativo).data
            })
        return Response({'ativo': False, 'alerta': None})


class ConjuntoVisaoAlerta(ReadOnlyModelViewSet):
    """Consulta de histórico de alertas emitidos (RF003, RNF07)."""
    queryset = Alerta.objects.select_related('area_risco', 'autor').all().order_by('-data_hora_emissao')
    serializer_class = SerializadorAlerta
    permission_classes = [IsAuthenticated]
