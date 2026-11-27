"""
Repositório de Acesso a Dados de Orientações de Prevenção (RF006)
"""
from typing import Optional, List
from .modelos import OrientacaoPrevencao


class RepositorioOrientacaoPrevencao:
    def obter_por_id(self, orientacao_id: int) -> Optional[OrientacaoPrevencao]:
        return OrientacaoPrevencao.objects.select_related('area_risco', 'publicado_por').filter(id=orientacao_id).first()

    def listar_todas(self) -> List[OrientacaoPrevencao]:
        return list(
            OrientacaoPrevencao.objects.select_related('area_risco', 'publicado_por').all().order_by('ordem_exibicao', 'id')
        )

    def salvar(self, orientacao: OrientacaoPrevencao) -> OrientacaoPrevencao:
        orientacao.save()
        return orientacao

    def excluir(self, orientacao: OrientacaoPrevencao) -> None:
        orientacao.delete()
