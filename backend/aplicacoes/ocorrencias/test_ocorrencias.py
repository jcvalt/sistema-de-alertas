"""
Testes Unitários do Módulo de Ocorrências (RF004, RS004, Tópico 1.2 da Ata)
"""
from django.test import TestCase
from rest_framework.exceptions import PermissionDenied
from aplicacoes.usuarios.modelos import Usuario
from aplicacoes.areas_risco.modelos import AreaRisco
from aplicacoes.moradores.modelos import Morador
from aplicacoes.ocorrencias.modelos import Ocorrencia
from aplicacoes.ocorrencias.servicos import ServicoOcorrencia


class TesteModuloOcorrencias(TestCase):
    def setUp(self):
        self.servico = ServicoOcorrencia()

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

        self.morador = Morador.objects.create(
            usuario=self.usuario_morador,
            cpf=self.usuario_morador.cpf,
            nome_completo=self.usuario_morador.nome_completo,
            celular=self.usuario_morador.celular,
            cep="57057-000",
            logradouro="Rua das Acácias",
            numero="120",
            bairro="Pinheiro",
            municipio="Maceió",
            area_risco=self.area_risco
        )

    def test_morador_notifica_ocorrencia_com_situacao_recebida(self):
        """RF004: Morador comunica evento estranho com situação inicial 'Recebida'."""
        dados = {
            'tipo': 'Rachadura em casa',
            'localizacao': 'Rua das Acácias, 120',
            'descricao': 'Fissuras diagonais na sala'
        }
        ocorrencia = self.servico.notificar_ocorrencia(dados, usuario=self.usuario_morador)

        self.assertIsNotNone(ocorrencia.id)
        self.assertEqual(ocorrencia.situacao, 'Recebida')
        self.assertEqual(ocorrencia.morador, self.morador)

    def test_orgao_marca_ocorrencia_como_improcedente(self):
        """RS004: O órgão pode avaliar e marcar ocorrência como 'Improcedente'."""
        ocorrencia = Ocorrencia.objects.create(
            morador=self.morador,
            tipo="Solo cedendo",
            localizacao="Rua das Acácias, 120",
            descricao="Solo estalando",
            situacao="Recebida"
        )
        atualizada = self.servico.atualizar_situacao(
            ocorrencia_id=ocorrencia.id,
            nova_situacao="Improcedente",
            parecer="Vistoria técnica in loco constatou inexistência de risco.",
            autor=self.agente_orgao
        )
        self.assertEqual(atualizada.situacao, 'Improcedente')
        self.assertEqual(atualizada.atualizado_por, self.agente_orgao)

    def test_morador_nao_pode_alterar_situacao_ocorrencia(self):
        """RF004: Morador NÃO PODE alterar a situação de ocorrências."""
        ocorrencia = Ocorrencia.objects.create(
            morador=self.morador,
            tipo="Outro",
            localizacao="Local",
            descricao="Desc",
            situacao="Recebida"
        )
        with self.assertRaises(PermissionDenied):
            self.servico.atualizar_situacao(
                ocorrencia_id=ocorrencia.id,
                nova_situacao="Resolvida",
                parecer="Morador tentando resolver",
                autor=self.usuario_morador
            )
