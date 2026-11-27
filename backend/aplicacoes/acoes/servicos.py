"""
Serviços de Negócio de Divulgação de Ações e Notícias (RF005)
Regra: Somente o órgão responsável publica; moradores apenas consultam.
"""
from rest_framework.exceptions import ValidationError, PermissionDenied
from .modelos import AcaoPublica
from .repositorios import RepositorioAcaoPublica


class ServicoAcaoPublica:
    def __init__(self, repositorio: RepositorioAcaoPublica = None):
        self._repositorio = repositorio or RepositorioAcaoPublica()

    def publicar_acao(self, dados: dict, autor) -> AcaoPublica:
        if not autor or autor.perfil not in ('orgao_responsavel', 'administrador'):
            raise PermissionDenied("Apenas o órgão responsável pode publicar ações e comunicados.")

        acao = AcaoPublica(
            titulo=dados.get('titulo'),
            texto=dados.get('texto'),
            area_risco=dados.get('area_risco'),
            tipo=dados.get('tipo', 'Ação em andamento'),
            publicado_por=autor
        )
        return self._repositorio.salvar(acao)

    def excluir_acao(self, acao_id: int, autor) -> None:
        if not autor or autor.perfil not in ('orgao_responsavel', 'administrador'):
            raise PermissionDenied("Apenas o órgão responsável pode excluir ações.")

        acao = self._repositorio.obter_por_id(acao_id)
        if not acao:
            raise ValidationError("Ação não encontrada.")

        self._repositorio.excluir(acao)
