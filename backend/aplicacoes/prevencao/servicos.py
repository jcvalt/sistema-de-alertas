"""
Serviços de Negócio de Orientações de Prevenção (RF006)
"""
from rest_framework.exceptions import ValidationError, PermissionDenied
from .modelos import OrientacaoPrevencao
from .repositorios import RepositorioOrientacaoPrevencao


class ServicoOrientacaoPrevencao:
    def __init__(self, repositorio: RepositorioOrientacaoPrevencao = None):
        self._repositorio = repositorio or RepositorioOrientacaoPrevencao()

    def cadastrar_orientacao(self, dados: dict, autor) -> OrientacaoPrevencao:
        if not autor or autor.perfil not in ('orgao_responsavel', 'administrador'):
            raise PermissionDenied("Apenas o órgão responsável pode cadastrar orientações de prevenção.")

        orientacao = OrientacaoPrevencao(
            titulo=dados.get('titulo'),
            conteudo=dados.get('conteudo'),
            categoria=dados.get('categoria'),
            area_risco=dados.get('area_risco'),
            ordem_exibicao=dados.get('ordem_exibicao', 0),
            publicado_por=autor
        )
        return self._repositorio.salvar(orientacao)

    def excluir_orientacao(self, orientacao_id: int, autor) -> None:
        if not autor or autor.perfil not in ('orgao_responsavel', 'administrador'):
            raise PermissionDenied("Apenas o órgão responsável pode excluir orientações.")

        orientacao = self._repositorio.obter_por_id(orientacao_id)
        if not orientacao:
            raise ValidationError("Orientação não encontrada.")

        self._repositorio.excluir(orientacao)
