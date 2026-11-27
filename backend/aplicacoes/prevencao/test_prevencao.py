"""
Testes Unitários do Módulo de Orientações de Prevenção (RF006)
"""
from django.test import TestCase
from rest_framework.exceptions import PermissionDenied
from aplicacoes.usuarios.modelos import Usuario
from aplicacoes.prevencao.modelos import OrientacaoPrevencao
from aplicacoes.prevencao.servicos import ServicoOrientacaoPrevencao


class TesteModuloPrevencao(TestCase):
    def setUp(self):
        self.servico = ServicoOrientacaoPrevencao()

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

    def test_orgao_cadastra_orientacao_sucesso(self):
        """RF006: Órgão responsável cadastra guia de prevenção."""
        dados = {
            'titulo': 'Antes: prepare-se',
            'conteudo': 'Separe documentos e lanterna.',
            'categoria': 'Antes: prepare-se',
            'ordem_exibicao': 1
        }
        orientacao = self.servico.cadastrar_orientacao(dados, autor=self.agente_orgao)
        self.assertIsNotNone(orientacao.id)
        self.assertEqual(orientacao.categoria, 'Antes: prepare-se')

    def test_morador_bloqueado_de_cadastrar_orientacao(self):
        """RF006: Morador NÃO PODE cadastrar guias de prevenção."""
        dados = {
            'titulo': 'Falso Guia',
            'conteudo': 'Conteúdo teste',
            'categoria': 'Durante: o que fazer'
        }
        with self.assertRaises(PermissionDenied):
            self.servico.cadastrar_orientacao(dados, autor=self.usuario_morador)
