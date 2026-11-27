"""
Testes Unitários do Módulo de Áreas de Risco (RF002)
"""
from django.test import TestCase
from rest_framework.exceptions import ValidationError
from aplicacoes.areas_risco.modelos import AreaRisco
from aplicacoes.areas_risco.servicos import ServicoAreaRisco


class TesteModuloAreasRisco(TestCase):
    def setUp(self):
        self.servico = ServicoAreaRisco()

    def test_cadastrar_area_sucesso(self):
        """RF002: Cadastro de nova área de risco com dados válidos."""
        dados = {
            'nome': 'Encosta do Pinheiro Teste',
            'bairro': 'Pinheiro',
            'municipio': 'Maceió',
            'delimitacao_geografica': 'Polígono Teste',
            'tipo_risco': 'Deslizamento',
            'nivel_risco_atual': 'Alto',
            'situacao': 'Ativa'
        }
        area = self.servico.cadastrar_area(dados)
        self.assertIsNotNone(area.id)
        self.assertEqual(area.nome, 'Encosta do Pinheiro Teste')

    def test_bloqueio_area_com_nome_duplicado(self):
        """RF002: Nome da área deve ser único."""
        dados = {
            'nome': 'Grotão Mutange Teste',
            'bairro': 'Mutange',
            'municipio': 'Maceió',
            'delimitacao_geografica': 'Polígono Teste',
            'tipo_risco': 'Deslizamento',
            'nivel_risco_atual': 'Médio',
            'situacao': 'Ativa'
        }
        self.servico.cadastrar_area(dados)
        with self.assertRaises(ValidationError):
            self.servico.cadastrar_area(dados)

    def test_alternar_situacao_preserva_registro(self):
        """RF002: Alternar situação (Desativar/Reativar) não exclui o registro."""
        dados = {
            'nome': 'Baixa do Jaraguá Teste',
            'bairro': 'Jaraguá',
            'municipio': 'Maceió',
            'delimitacao_geografica': 'Bacia',
            'tipo_risco': 'Alagamento',
            'nivel_risco_atual': 'Baixo',
            'situacao': 'Ativa'
        }
        area = self.servico.cadastrar_area(dados)
        self.assertEqual(area.situacao, 'Ativa')

        desativada = self.servico.alternar_situacao(area.id)
        self.assertEqual(desativada.situacao, 'Desativada')

        reativada = self.servico.alternar_situacao(area.id)
        self.assertEqual(reativada.situacao, 'Ativa')
