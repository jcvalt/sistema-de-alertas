"""
Repositório de Acesso a Dados de Alertas (RF003)
"""
from typing import Optional, List
from .modelos import Alerta, EntregaAlerta


class RepositorioAlerta:
    def obter_por_id(self, alerta_id: int) -> Optional[Alerta]:
        return Alerta.objects.select_related('area_risco', 'autor').filter(id=alerta_id).first()

    def obter_alerta_ativo_por_area(self, area_risco_id: int) -> Optional[Alerta]:
        return Alerta.objects.select_related('area_risco', 'autor').filter(
            area_risco_id=area_risco_id,
            situacao='Ativo'
        ).first()

    def obter_ultimo_alerta_ativo(self) -> Optional[Alerta]:
        return Alerta.objects.select_related('area_risco', 'autor').filter(
            situacao='Ativo'
        ).order_by('-data_hora_emissao').first()

    def listar_historico(self) -> List[Alerta]:
        return list(Alerta.objects.select_related('area_risco', 'autor').all().order_by('-data_hora_emissao'))

    def salvar(self, alerta: Alerta) -> Alerta:
        alerta.save()
        return alerta
