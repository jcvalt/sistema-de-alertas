"""
Visões e ViewSets do Módulo de Ocorrências (RF004, RS004)
"""
from rest_framework.views import APIView
from rest_framework.viewsets import ReadOnlyModelViewSet
from rest_framework.response import Response
from rest_framework import status
from rest_framework.decorators import action
from rest_framework.parsers import MultiPartParser, FormParser, JSONParser

from nucleo.permissoes import PermissaoMorador, PermissaoOrgaoResponsavel, PermissaoOrgaoOuAdministrador
from nucleo.limitadores import LimitadorFrequenciaOcorrencia
from .modelos import Ocorrencia
from .serializadores import (
    SerializadorCriacaoOcorrencia,
    SerializadorOcorrencia,
    SerializadorAlterarSituacaoOcorrencia
)
from .servicos import ServicoOcorrencia
from aplicacoes.moradores.modelos import Morador


class VisaoNotificarOcorrencia(APIView):
    """
    Endpoint para envio de ocorrência pelo morador (RF004, RS004).
    Possui controle de throttling (limitação de envios - RS004) e suporte a upload de fotos.
    """
    permission_classes = [PermissaoMorador]
    throttle_classes = [LimitadorFrequenciaOcorrencia]
    parser_classes = [MultiPartParser, FormParser, JSONParser]

    def post(self, request):
        serializador = SerializadorCriacaoOcorrencia(data=request.data)
        serializador.is_valid(raise_exception=True)

        servico = ServicoOcorrencia()
        ocorrencia = servico.notificar_ocorrencia(
            dados=serializador.validated_data,
            usuario=request.user
        )

        return Response(
            SerializadorOcorrencia(ocorrencia, context={'request': request}).data,
            status=status.HTTP_201_CREATED
        )


class VisaoMinhasOcorrencias(APIView):
    """
    Lista as ocorrências enviadas pelo morador autenticado (RF004).
    """
    permission_classes = [PermissaoMorador]

    def get(self, request):
        morador = Morador.objects.filter(usuario=request.user).first()
        if not morador:
            return Response([])
        ocorrencias = Ocorrencia.objects.filter(morador=morador).order_by('-data_hora_registro')
        return Response(SerializadorOcorrencia(ocorrencias, many=True, context={'request': request}).data)


class ConjuntoVisaoOcorrencia(ReadOnlyModelViewSet):
    """
    Painel do Órgão Responsável: Listagem geral de ocorrências e alteração de situação (RF004, RS004).
    """
    queryset = Ocorrencia.objects.select_related('morador', 'morador__area_risco').all().order_by('-data_hora_registro')
    serializer_class = SerializadorOcorrencia
    permission_classes = [PermissaoOrgaoOuAdministrador]

    @action(detail=True, methods=['patch'], url_path='situacao', permission_classes=[PermissaoOrgaoResponsavel])
    def alterar_situacao(self, request, pk=None):
        serializador = SerializadorAlterarSituacaoOcorrencia(data=request.data)
        serializador.is_valid(raise_exception=True)

        servico = ServicoOcorrencia()
        ocorrencia_atualizada = servico.atualizar_situacao(
            ocorrencia_id=int(pk),
            nova_situacao=serializador.validated_data['situacao'],
            parecer=serializador.validated_data.get('parecer_orgao', ''),
            autor=request.user
        )

        return Response(
            SerializadorOcorrencia(ocorrencia_atualizada, context={'request': request}).data,
            status=status.HTTP_200_OK
        )
