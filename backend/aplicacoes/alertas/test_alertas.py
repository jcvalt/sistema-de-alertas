"""
Testes Unitários do Módulo de Alertas (RF003, RS001, Tópicos 1.2 e 2 da Ata)
"""
from django.test import TestCase
from rest_framework.exceptions import PermissionDenied
from aplicacoes.usuarios.modelos import Usuario
from aplicacoes.areas_risco.modelos import AreaRisco
from aplicacoes.moradores.modelos import Morador
from aplicacoes.alertas.modelos import Alerta, EntregaAlerta
from aplicacoes.alertas.servicos import ServicoAlerta


class TesteModuloAlertas(TestCase):
    def setUp(self):
        self.servico = ServicoAlerta()

        # Órgão responsável
        self.agente_orgao = Usuario.objects.create(
            nome_completo="Defesa Civil Agente",
            cpf="111.222.333-44",
            email="agente@defesa.al.gov.br",
            celular="(82) 98888-0001",
            perfil="orgao_responsavel",
            orgao_instituicao="Defesa Civil de Maceió",
            segundo_fator_ativo=True
        )

        # Morador comum
        self.usuario_morador = Usuario.objects.create(
            nome_completo="Maria Silva",
            cpf="222.333.444-55",
            email="maria@teste.com",
            celular="(82) 99999-0002",
            perfil="morador"
        )

        # Área de risco
        self.area_risco = AreaRisco.objects.create(
            nome="Encosta do Pinheiro",
            bairro="Pinheiro",
            municipio="Maceió",
            delimitacao_geografica="Polígono",
            tipo_risco="Deslizamento",
            nivel_risco_atual="Alto",
            situacao="Ativa"
        )

        # Cadastra 3 moradores reais na área
        for i in range(1, 4):
            usr = Usuario.objects.create(
                nome_completo=f"Morador {i}",
                cpf=f"333.444.555-0{i}",
                email=f"morador{i}@teste.com",
                celular=f"(82) 99999-000{i}",
                perfil="morador"
            )
            Morador.objects.create(
                usuario=usr,
                cpf=usr.cpf,
                nome_completo=usr.nome_completo,
                celular=usr.celular,
                cep="57057-000",
                logradouro="Rua das Acácias",
                numero=str(i * 10),
                bairro="Pinheiro",
                municipio="Maceió",
                area_risco=self.area_risco
            )

    def test_emissao_alerta_por_orgao_calcula_moradores_reais(self):
        """RF003 / Ata Tópico 2: Alerta com nível, gravidade, horário e moradores REAIS."""
        dados = {
            'nivel': 'Emergência',
            'gravidade': 'Alta',
            'area_risco': self.area_risco,
            'localizacao_especifica': 'Encosta do Pinheiro - Setor Alto',
            'descricao_orientacoes': 'Risco iminente de deslizamento. Evacuar a área.'
        }
        resultado = self.servico.emitir_alerta(dados, autor=self.agente_orgao)

        alerta = resultado['alerta']
        self.assertEqual(alerta.nivel, 'Emergência')
        self.assertEqual(alerta.gravidade, 'Alta')
        self.assertEqual(alerta.situacao, 'Ativo')
        self.assertEqual(alerta.total_moradores_notificados, 3)  # Exatamente os 3 moradores reais do banco
        self.assertEqual(resultado['total_entregues_real'], 3)

        # Fila de entrega registrada (RS006)
        self.assertEqual(EntregaAlerta.objects.filter(alerta=alerta).count(), 3)

    def test_bloqueio_emissao_alerta_por_morador(self):
        """Ata Tópico 1.2 / RS001: Morador NÃO PODE emitir alertas sob hipótese alguma."""
        dados = {
            'nivel': 'Alerta',
            'gravidade': 'Média',
            'area_risco': self.area_risco,
            'descricao_orientacoes': 'Tentativa de emissão inválida'
        }
        with self.assertRaises(PermissionDenied):
            self.servico.emitir_alerta(dados, autor=self.usuario_morador)

    def test_encerrar_alerta_ativo(self):
        """RF003: Órgão pode encerrar um alerta ativo."""
        dados = {
            'nivel': 'Atenção',
            'gravidade': 'Baixa',
            'area_risco': self.area_risco,
            'descricao_orientacoes': 'Alerta temporário'
        }
        resultado = self.servico.emitir_alerta(dados, autor=self.agente_orgao)
        alerta = resultado['alerta']

        encerrado = self.servico.encerrar_alerta(alerta.id, autor=self.agente_orgao)
        self.assertEqual(encerrado.situacao, 'Encerrado')
        self.assertIsNotNone(encerrado.data_hora_encerramento)
