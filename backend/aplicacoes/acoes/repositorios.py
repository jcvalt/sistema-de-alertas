"""
Repositório de Acesso a Dados de Ações e Notícias (RF005)
"""
from typing import Optional, List
from .modelos import AcaoPublica


class RepositorioAcaoPublica:
    def obter_por_id(self, acao_id: int) -> Optional[AcaoPublica]:
        return AcaoPublica.objects.select_related('area_risco', 'publicado_por').filter(id=acao_id).first()

    def listar_todas(self) -> List[AcaoPublica]:
        return list(
            AcaoPublica.objects.select_related('area_risco', 'publicado_por').all().order_by('-data_publicacao')
        )

    def salvar(self, acao: AcaoPublica) -> AcaoPublica:
        acao.save()
        return acao

    def excluir(self, acao: AcaoPublica) -> None:
        acao.delete()
