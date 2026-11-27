"""
Testes Unitários do Módulo de Ações e Notícias (RF005)
"""
from django.test import TestCase
from rest_framework.exceptions import PermissionDenied
from aplicacoes.usuarios.modelos import Usuario
from aplicacoes.areas_risco.modelos import AreaRisco
from aplicacoes.acoes.modelos import AcaoPublica
from aplicacoes.acoes.servicos import ServicoAcaoPublica


class TesteModuloAcoes(TestCase):
    def setUp(self):
        self.servico = ServicoAcaoPublica()

        self.agente_orgao = Usuario.objects.create(
            nome_completo="Defesa Civil Agente",
            cpf="111.222.333-44",
            email="agente@defesa.al.gov.br",
            celular="(82) 98888-0001",
            perfil="orgao_responsavel",
            orgao_instituicao="Defesa Civil"
        )

        self.usuario_morador = Usuario.objects.create(
            nome_completo="Maria Silva",
            cpf="222.333.444-55",
            email="maria@teste.com",
            celular="(82) 99999-0002",
            perfil="morador"
        )

        self.area_risco = AreaRisco.objects.create(
            nome="Encosta do Pinheiro",
            bairro="Pinheiro",
            municipio="Maceió",
            delimitacao_geografica="Polígono",
            tipo_risco="Deslizamento",
            nivel_risco_atual="Alto",
            situacao="Ativa"
        )

    def test_orgao_publica_acao_com_sucesso(self):
        """RF005: Órgão responsável publica ação com sucesso."""
        dados = {
            'titulo': 'Obra de contenção de barreira',
            'texto': 'Instalação de muro de arrimo e drenagem.',
            'tipo': 'Ação em andamento',
            'area_risco': self.area_risco
        }
        acao = self.servico.publicar_acao(dados, autor=self.agente_orgao)
        self.assertIsNotNone(acao.id)
        self.assertEqual(acao.titulo, 'Obra de contenção de barreira')
        self.assertEqual(acao.publicado_por, self.agente_orgao)

    def test_morador_bloqueado_de_publicar_acao(self):
        """RF005: Morador NÃO PODE publicar ações do órgão público."""
        dados = {
            'titulo': 'Ação Falsa',
            'texto': 'Texto teste',
            'tipo': 'Comunicado'
        }
        with self.assertRaises(PermissionDenied):
            self.servico.publicar_acao(dados, autor=self.usuario_morador)
