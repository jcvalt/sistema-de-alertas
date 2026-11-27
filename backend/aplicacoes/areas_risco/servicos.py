"""
Serviços de Negócio de Cadastro de Áreas de Risco (RF002)
Regras:
- Somente o órgão responsável pode criar, alterar ou desativar áreas.
- Áreas NUNCA são excluídas do banco de dados (preservação de histórico).
"""
from rest_framework.exceptions import ValidationError
from .modelos import AreaRisco
from .repositorios import RepositorioAreaRisco


class ServicoAreaRisco:
    def __init__(self, repositorio: RepositorioAreaRisco = None):
        self._repositorio = repositorio or RepositorioAreaRisco()

    def cadastrar_area(self, dados: dict) -> AreaRisco:
        nome = dados.get('nome')
        if self._repositorio.obter_por_nome(nome):
            raise ValidationError(f"Já existe uma área de risco cadastrada com o nome '{nome}'.")

        area = AreaRisco(**dados)
        return self._repositorio.salvar(area)

    def atualizar_area(self, area_id: int, dados: dict) -> AreaRisco:
        area = self._repositorio.obter_por_id(area_id)
        if not area:
            raise ValidationError("Área de risco não encontrada.")

        nome = dados.get('nome')
        if nome and nome != area.nome:
            existente = self._repositorio.obter_por_nome(nome)
            if existente and existente.id != area.id:
                raise ValidationError(f"Já existe outra área cadastrada com o nome '{nome}'.")

        for campo, valor in dados.items():
            setattr(area, campo, valor)

        return self._repositorio.salvar(area)

    def alternar_situacao(self, area_id: int) -> AreaRisco:
        """Alterna a situação entre Ativa e Desativada preservando o histórico (RF002)."""
        area = self._repositorio.obter_por_id(area_id)
        if not area:
            raise ValidationError("Área de risco não encontrada.")

        area.situacao = 'Ativa' if area.situacao == 'Desativada' else 'Desativada'
        return self._repositorio.salvar(area)
