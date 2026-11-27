"""
Serviços de Negócio de Sensores de Monitoramento (RF007, Tópico 3 da Ata)
Regras:
- Leitura acima do limite gera AVISO ao órgão responsável.
- O órgão avalia o aviso e decide se emite alerta público manualmente (RF003).
"""
from decimal import Decimal
from django.utils import timezone
from rest_framework.exceptions import ValidationError, PermissionDenied
from .modelos import SensorMonitoramento, LeituraSensor, AvisoSensor
from .repositorios import RepositorioSensor


class ServicoSensor:
    def __init__(self, repositorio: RepositorioSensor = None):
        self._repositorio = repositorio or RepositorioSensor()

    def cadastrar_sensor(self, dados: dict, autor) -> SensorMonitoramento:
        if not autor or autor.perfil not in ('orgao_responsavel', 'administrador'):
            raise PermissionDenied("Apenas o órgão responsável pode cadastrar sensores de monitoramento.")

        identificacao = dados.get('identificacao')
        if self._repositorio.obter_por_identificacao(identificacao):
            raise ValidationError(f"Já existe sensor cadastrado com a identificação '{identificacao}'.")

        sensor = SensorMonitoramento(**dados)
        return self._repositorio.salvar(sensor)

    def processar_leitura(self, identificacao_sensor: str, valor_lido: Decimal) -> dict:
        """
        Recebe leitura de telemetria externa e gera aviso caso o limite seja excedido (RF007).
        """
        sensor = self._repositorio.obter_por_identificacao(identificacao_sensor)
        if not sensor:
            raise ValidationError(f"Sensor com identificação '{identificacao_sensor}' não encontrado.")

        if sensor.situacao != 'Ativo':
            raise ValidationError(f"O sensor '{identificacao_sensor}' está inativo.")

        limite_excedido = Decimal(str(valor_lido)) >= sensor.limite_referencia_maximo

        leitura = LeituraSensor.objects.create(
            sensor=sensor,
            valor_lido=valor_lido,
            limite_excedido=limite_excedido
        )

        aviso_gerado = None
        if limite_excedido:
            # RF007: Gera aviso interno ao órgão para tomada de decisão
            aviso_gerado = AvisoSensor.objects.create(
                sensor=sensor,
                leitura=leitura,
                descricao_aviso=(
                    f"Sensor {sensor.identificacao} na área {sensor.area_risco.nome} registrou "
                    f"{valor_lido} {sensor.unidade_medida}, excedendo o limite de {sensor.limite_referencia_maximo}."
                ),
                situacao='Pendente'
            )

        return {
            'leitura': leitura,
            'limite_excedido': limite_excedido,
            'aviso_id': aviso_gerado.id if aviso_gerado else None
        }

    def avaliar_aviso(self, aviso_id: int, nova_situacao: str, autor) -> AvisoSensor:
        if not autor or autor.perfil not in ('orgao_responsavel', 'administrador'):
            raise PermissionDenied("Apenas o órgão responsável pode avaliar avisos de sensores.")

        aviso = AvisoSensor.objects.filter(id=aviso_id).first()
        if not aviso:
            raise ValidationError("Aviso não encontrado.")

        aviso.situacao = nova_situacao
        aviso.avaliado_por = autor
        aviso.data_hora_avaliacao = timezone.now()
        aviso.save()
        return aviso
