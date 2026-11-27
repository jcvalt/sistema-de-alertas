"""
Testes Unitários do Módulo de Sensores (RF007, Tópico 3 da Ata)
"""
from decimal import Decimal
from django.test import TestCase
from aplicacoes.usuarios.modelos import Usuario
from aplicacoes.areas_risco.modelos import AreaRisco
from aplicacoes.sensores.modelos import SensorMonitoramento, AvisoSensor
from aplicacoes.sensores.servicos import ServicoSensor


class TesteModuloSensores(TestCase):
    def setUp(self):
        self.servico = ServicoSensor()

        self.agente_orgao = Usuario.objects.create(
            nome_completo="Defesa Civil Agente",
            cpf="111.222.333-44",
            email="agente@defesa.al.gov.br",
            celular="(82) 98888-0001",
            perfil="orgao_responsavel",
            orgao_instituicao="Defesa Civil"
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

        # Cadastro de sensor com tipo em texto livre (Tópico 3 da Ata)
        self.sensor = SensorMonitoramento.objects.create(
            identificacao="SNS-TESTE-01",
            tipo_sensor="Pluviômetro e inclinômetro de solo em encosta",
            area_risco=self.area_risco,
            limite_referencia_maximo=Decimal('50.00'),
            unidade_medida="mm/h",
            situacao="Ativo"
        )

    def test_leitura_abaixo_do_limite_nao_gera_aviso(self):
        """RF007: Leituras normais não disparam avisos."""
        resultado = self.servico.processar_leitura(
            identificacao_sensor="SNS-TESTE-01",
            valor_lido=Decimal('25.50')
        )
        self.assertFalse(resultado['limite_excedido'])
        self.assertIsNone(resultado['aviso_id'])
        self.assertEqual(AvisoSensor.objects.count(), 0)

    def test_leitura_acima_do_limite_gera_aviso_ao_orgao(self):
        """RF007: Leituras acima do limite de referência geram aviso interno para o órgão."""
        resultado = self.servico.processar_leitura(
            identificacao_sensor="SNS-TESTE-01",
            valor_lido=Decimal('55.00')
        )
        self.assertTrue(resultado['limite_excedido'])
        self.assertIsNotNone(resultado['aviso_id'])

        aviso = AvisoSensor.objects.get(id=resultado['aviso_id'])
        self.assertEqual(aviso.situacao, 'Pendente')
        self.assertIn("SNS-TESTE-01", aviso.descricao_aviso)

    def test_orgao_avalia_aviso(self):
        """RF007: Órgão responsável avalia o aviso gerado."""
        resultado = self.servico.processar_leitura(
            identificacao_sensor="SNS-TESTE-01",
            valor_lido=Decimal('60.00')
        )
        aviso = self.servico.avaliar_aviso(
            aviso_id=resultado['aviso_id'],
            nova_situacao="Avaliado",
            autor=self.agente_orgao
        )
        self.assertEqual(aviso.situacao, 'Avaliado')
        self.assertEqual(aviso.avaliado_por, self.agente_orgao)
