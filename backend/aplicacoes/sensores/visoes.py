"""
Visões e ViewSets do Módulo de Sensores (RF007)
"""
from rest_framework.views import APIView
from rest_framework.viewsets import ModelViewSet, ReadOnlyModelViewSet
from rest_framework.response import Response
from rest_framework import status
from rest_framework.decorators import action
from rest_framework.permissions import AllowAny, IsAuthenticated

from nucleo.permissoes import PermissaoOrgaoOuAdministrador, PermissaoOrgaoResponsavel
from .modelos import SensorMonitoramento, LeituraSensor, AvisoSensor
from .serializadores import (
    SerializadorSensorMonitoramento,
    SerializadorEntradaLeitura,
    SerializadorLeituraSensor,
    SerializadorAvisoSensor,
    SerializadorAvaliarAviso
)
from .servicos import ServicoSensor


class VisaoReceberLeitura(APIView):
    """
    Endpoint genérico para telemetria de sensores (RF007).
    Recebe leituras via HTTP e avalia limites de referência.
    """
    permission_classes = [AllowAny]

    def post(self, request):
        serializador = SerializadorEntradaLeitura(data=request.data)
        serializador.is_valid(raise_exception=True)

        servico = ServicoSensor()
        resultado = servico.processar_leitura(
            identificacao_sensor=serializador.validated_data['identificacao_sensor'],
            valor_lido=serializador.validated_data['valor_lido']
        )

        return Response({
            'sucesso': True,
            'limite_excedido': resultado['limite_excedido'],
            'aviso_id': resultado['aviso_id'],
            'mensagem': 'Aviso gerado ao órgão responsável.' if resultado['limite_excedido'] else 'Leitura processada dentro dos limites.'
        }, status=status.HTTP_201_CREATED)


class ConjuntoVisaoSensor(ModelViewSet):
    """Gestão e cadastro de sensores vinculados às áreas de risco (RF007)."""
    queryset = SensorMonitoramento.objects.select_related('area_risco').all()
    serializer_class = SerializadorSensorMonitoramento
    permission_classes = [PermissaoOrgaoOuAdministrador]

    def perform_create(self, serializer):
        servico = ServicoSensor()
        sensor = servico.cadastrar_sensor(serializer.validated_data, autor=self.request.user)
        serializer.instance = sensor


class ConjuntoVisaoAvisoSensor(ReadOnlyModelViewSet):
    """Listagem e avaliação de avisos disparados por leituras críticas (RF007)."""
    queryset = AvisoSensor.objects.select_related('sensor', 'sensor__area_risco', 'leitura', 'avaliado_por').all().order_by('-data_hora_aviso')
    serializer_class = SerializadorAvisoSensor
    permission_classes = [PermissaoOrgaoOuAdministrador]

    @action(detail=True, methods=['patch'], url_path='avaliar', permission_classes=[PermissaoOrgaoResponsavel])
    def avaliar_aviso(self, request, pk=None):
        serializador = SerializadorAvaliarAviso(data=request.data)
        serializador.is_valid(raise_exception=True)

        servico = ServicoSensor()
        aviso_atualizado = servico.avaliar_aviso(
            aviso_id=int(pk),
            nova_situacao=serializador.validated_data['situacao'],
            autor=request.user
        )

        return Response(SerializadorAvisoSensor(aviso_atualizado).data, status=status.HTTP_200_OK)
