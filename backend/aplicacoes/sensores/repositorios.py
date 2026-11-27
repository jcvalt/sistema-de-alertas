"""
Repositório de Acesso a Dados de Sensores (RF007)
"""
from typing import Optional, List
from .modelos import SensorMonitoramento, LeituraSensor, AvisoSensor


class RepositorioSensor:
    def obter_por_id(self, sensor_id: int) -> Optional[SensorMonitoramento]:
        return SensorMonitoramento.objects.select_related('area_risco').filter(id=sensor_id).first()

    def obter_por_identificacao(self, identificacao: str) -> Optional[SensorMonitoramento]:
        return SensorMonitoramento.objects.select_related('area_risco').filter(identificacao=identificacao).first()

    def listar_todos(self) -> List[SensorMonitoramento]:
        return list(SensorMonitoramento.objects.select_related('area_risco').all().order_by('identificacao'))

    def salvar(self, sensor: SensorMonitoramento) -> SensorMonitoramento:
        sensor.save()
        return sensor

    def registrar_leitura(self, leitura: LeituraSensor) -> LeituraSensor:
        leitura.save()
        return leitura

    def gerar_aviso(self, aviso: AvisoSensor) -> AvisoSensor:
        aviso.save()
        return aviso
