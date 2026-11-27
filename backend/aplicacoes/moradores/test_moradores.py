"""
Testes Unitários do Módulo de Moradores (RF001, RF009, RS002, RS003)
"""
from django.test import TestCase
from rest_framework.exceptions import ValidationError
from aplicacoes.usuarios.modelos import Usuario
from aplicacoes.areas_risco.modelos import AreaRisco
from nucleo.auditoria import RegistroAuditoria
from aplicacoes.moradores.modelos import Morador, HistoricoMorador
from aplicacoes.moradores.servicos import ServicoMorador


class TesteModuloMoradores(TestCase):
    def setUp(self):
        self.servico = ServicoMorador()

        # Cria órgão responsável para autor de testes
        self.agente_orgao = Usuario.objects.create(
            nome_completo="Agente Defesa Civil",
            cpf="111.111.111-11",
            email="agente@defesa.al.gov.br",
            celular="(82) 98888-1111",
            perfil="orgao_responsavel",
            orgao_instituicao="Defesa Civil"
        )

        # Cria usuário morador
        self.usuario_morador = Usuario.objects.create(
            nome_completo="Maria da Silva",
            cpf="123.456.789-00",
            email="maria@teste.com",
            celular="(82) 99999-0000",
            perfil="morador"
        )

        # Cria área de risco ativa
        self.area_risco = AreaRisco.objects.create(
            nome="Encosta do Pinheiro",
            bairro="Pinheiro",
            municipio="Maceió",
            delimitacao_geografica="Polígono Teste",
            tipo_risco="Deslizamento",
            nivel_risco_atual="Alto",
            situacao="Ativa"
        )

    def test_cadastrar_morador_com_criptografia_saude(self):
        """RF001 / RS002: Cadastro grava dados de saúde criptografados e gera histórico."""
        dados = {
            'usuario': self.usuario_morador,
            'cpf': '123.456.789-00',
            'nome_completo': 'Maria da Silva',
            'celular': '(82) 99999-0000',
            'cep': '57057-000',
            'logradouro': 'Rua das Acácias',
            'numero': '120',
            'bairro': 'Pinheiro',
            'municipio': 'Maceió',
            'estado': 'AL',
            'area_risco': self.area_risco,
            'quantidade_pessoas_residencia': 4,
            'possui_cadeirante': True,
            'quantidade_cadeirantes': 1,
            'possui_necessidade_especial': True,
            'descricao_necessidade_especial': 'Hipertensão e diabetes'
        }
        morador = self.servico.cadastrar_morador(dados, autor=self.agente_orgao)

        self.assertIsNotNone(morador.id)
        # O campo criptografado no banco não deve estar em texto puro (RS002)
        self.assertNotEqual(morador.descricao_necessidade_especial_criptografada, 'Hipertensão e diabetes')
        # A propriedade descriptografa corretamente
        self.assertEqual(morador.descricao_necessidade_especial, 'Hipertensão e diabetes')
        # Histórico de cadastro criado
        self.assertTrue(HistoricoMorador.objects.filter(morador=morador).exists())

    def test_bloqueio_alteracao_cpf(self):
        """RF001: O CPF identifica o morador e NÃO pode ser alterado."""
        morador = Morador.objects.create(
            usuario=self.usuario_morador,
            cpf="123.456.789-00",
            nome_completo="Maria da Silva",
            celular="(82) 99999-0000",
            cep="57057-000",
            logradouro="Rua das Acácias",
            numero="120",
            bairro="Pinheiro",
            municipio="Maceió",
            area_risco=self.area_risco
        )
        with self.assertRaises(ValidationError):
            self.servico.atualizar_morador(
                morador_id=morador.id,
                dados_novos={'cpf': '999.888.777-66'},
                autor=self.agente_orgao
            )

    def test_consulta_emergencia_gera_auditoria(self):
        """RF009 / RS003: Todo acesso à consulta de moradores em emergência deve gerar log."""
        Morador.objects.create(
            usuario=self.usuario_morador,
            cpf="123.456.789-00",
            nome_completo="Maria da Silva",
            celular="(82) 99999-0000",
            cep="57057-000",
            logradouro="Rua das Acácias",
            numero="120",
            bairro="Pinheiro",
            municipio="Maceió",
            area_risco=self.area_risco
        )
        resultado = self.servico.consultar_emergencia(
            usuario=self.agente_orgao,
            area_risco_id=self.area_risco.id,
            ip_origem="127.0.0.1"
        )
        self.assertEqual(len(resultado), 1)

        # Verifica se o log de auditoria foi gravado
        log = RegistroAuditoria.objects.filter(
            usuario=self.agente_orgao,
            tipo_operacao='CONSULTA_MORADORES_EMERGENCIA'
        ).first()
        self.assertIsNotNone(log)
        self.assertEqual(log.area_risco, self.area_risco)
