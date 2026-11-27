"""
Visões e ViewSets do Módulo de Moradores (RF001, RF009, RS003)
"""
from rest_framework.views import APIView
from rest_framework.viewsets import ModelViewSet
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.decorators import action

from nucleo.permissoes import PermissaoOrgaoResponsavel, PermissaoMorador, PermissaoOrgaoOuAdministrador
from .modelos import Morador, HistoricoMorador
from .serializadores import (
    SerializadorMorador,
    SerializadorMoradorConsultaEmergencia,
    SerializadorHistoricoMorador
)
from .servicos import ServicoMorador


class VisaoMeuCadastroMorador(APIView):
    """
    Endpoint para consulta e atualização dos dados do próprio morador logado (RF001).
    """
    permission_classes = [IsAuthenticated]

    def get(self, request):
        morador = Morador.objects.filter(usuario=request.user).first()
        if not morador:
            return Response(
                {'id': None, 'mensagem': 'Perfil de morador não vinculado a este usuário.'},
                status=status.HTTP_200_OK
            )
        return Response(SerializadorMorador(morador).data)

    def put(self, request):
        morador = Morador.objects.filter(usuario=request.user).first()
        if not morador:
            return Response(
                {'mensagem': 'Perfil de morador não encontrado para este usuário.'},
                status=status.HTTP_404_NOT_FOUND
            )
        servico = ServicoMorador()
        morador_atualizado = servico.atualizar_morador(
            morador_id=morador.id,
            dados_novos=request.data,
            autor=request.user
        )
        return Response(SerializadorMorador(morador_atualizado).data)


class VisaoConsultaEmergenciaMoradores(APIView):
    """
    Consulta de Moradores por Área em Emergência (RF009, RS003, RS005).
    Acesso restrito a usuários com perfil de Órgão Responsável.
    Gera registro de auditoria compulsório a cada chamada.
    """
    permission_classes = [PermissaoOrgaoResponsavel]

    def get(self, request):
        area_id = request.query_params.get('area_id', None)
        ip_origem = request.META.get('REMOTE_ADDR')

        servico = ServicoMorador()
        moradores = servico.consultar_emergencia(
            usuario=request.user,
            area_risco_id=area_id,
            ip_origem=ip_origem
        )

        serializador = SerializadorMoradorConsultaEmergencia(moradores, many=True)
        return Response(serializador.data, status=status.HTTP_200_OK)


class ConjuntoVisaoMorador(ModelViewSet):
    """
    CRUD administrativo de Moradores (RF001).
    Permite ao órgão/administrador cadastrar moradores ou consultar histórico.
    """
    queryset = Morador.objects.select_related('area_risco', 'usuario').all()
    serializer_class = SerializadorMorador
    permission_classes = [PermissaoOrgaoOuAdministrador]

    def perform_create(self, serializer):
        servico = ServicoMorador()
        morador = servico.cadastrar_morador(serializer.validated_data, autor=self.request.user)
        serializer.instance = morador

    def perform_update(self, serializer):
        servico = ServicoMorador()
        morador = servico.atualizar_morador(
            morador_id=serializer.instance.id,
            dados_novos=serializer.validated_data,
            autor=self.request.user
        )
        serializer.instance = morador

    @action(detail=True, methods=['get'], url_path='historico')
    def historico(self, request, pk=None):
        """RF001 / RNF07: Retorna o histórico de alterações cadastrais do morador."""
        historicos = HistoricoMorador.objects.filter(morador_id=pk).order_by('-data_hora')
        serializador = SerializadorHistoricoMorador(historicos, many=True)
        return Response(serializador.data)
