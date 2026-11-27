"""
Repositório de Acesso a Dados de Áreas de Risco (RF002)
"""
from typing import Optional, List
from .modelos import AreaRisco


class RepositorioAreaRisco:
    def obter_por_id(self, area_id: int) -> Optional[AreaRisco]:
        return AreaRisco.objects.filter(id=area_id).first()

    def obter_por_nome(self, nome: str) -> Optional[AreaRisco]:
        return AreaRisco.objects.filter(nome__iexact=nome).first()

    def listar_todas(self) -> List[AreaRisco]:
        return list(AreaRisco.objects.all())

    def listar_ativas_ou_monitoradas(self) -> List[AreaRisco]:
        return list(AreaRisco.objects.filter(situacao__in=['Ativa', 'Em monitoramento']))

    def salvar(self, area: AreaRisco) -> AreaRisco:
        area.save()
        return area
