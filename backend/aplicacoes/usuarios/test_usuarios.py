"""
Testes Unitários do Módulo de Usuários (RF008, RS001)
"""
from django.test import TestCase
from rest_framework.exceptions import ValidationError
from aplicacoes.usuarios.modelos import Usuario
from aplicacoes.usuarios.servicos import ServicoUsuario


class TesteModuloUsuarios(TestCase):
    def setUp(self):
        self.servico = ServicoUsuario()
        self.admin = Usuario(
            nome_completo="Admin Teste",
            cpf="000.111.222-33",
            email="admin.teste@alerta.gov.br",
            celular="(82) 99999-0001",
            perfil="administrador"
        )
        self.admin.definir_senha("Senha@123")
        self.admin.save()

    def test_criacao_usuario_orgao_por_admin(self):
        """RF008: Administrador pode criar perfil de órgão responsável com 2FA."""
        dados = {
            'nome_completo': 'Defesa Civil Agente',
            'cpf': '111.222.333-44',
            'email': 'agente@defesacivil.al.gov.br',
            'celular': '(82) 99999-0002',
            'perfil': 'orgao_responsavel',
            'orgao_instituicao': 'Defesa Civil de Maceió',
            'senha': 'SenhaForte@2026'
        }
        usuario = self.servico.cadastrar_usuario(dados, autor=self.admin)
        self.assertIsNotNone(usuario.id)
        self.assertTrue(usuario.segundo_fator_ativo)
        self.assertIsNotNone(usuario.segundo_fator_segredo)

    def test_bloqueio_criacao_orgao_sem_permissao_admin(self):
        """RF008: Não-administrador não pode cadastrar perfil de órgão."""
        morador = Usuario(
            nome_completo="Morador Teste",
            cpf="222.333.444-55",
            email="morador@email.com",
            celular="(82) 99999-0003",
            perfil="morador"
        )
        morador.definir_senha("Senha@123")
        morador.save()

        dados = {
            'nome_completo': 'Invasor',
            'cpf': '999.888.777-66',
            'email': 'invasor@email.com',
            'celular': '(82) 99999-0004',
            'perfil': 'orgao_responsavel',
            'orgao_instituicao': 'Falso Órgão',
            'senha': 'Senha@123'
        }
        with self.assertRaises(ValidationError):
            self.servico.cadastrar_usuario(dados, autor=morador)

    def test_alternar_situacao_sem_exclusao(self):
        """RF008: Usuários nunca são excluídos, apenas inativados."""
        dados = {
            'nome_completo': 'Morador Inativar',
            'cpf': '333.444.555-66',
            'email': 'morador.inativar@email.com',
            'celular': '(82) 99999-0005',
            'perfil': 'morador',
            'senha': 'Senha@123'
        }
        usuario = self.servico.cadastrar_usuario(dados, autor=self.admin)
        self.assertEqual(usuario.situacao, 'ativo')

        atualizado = self.servico.alternar_situacao(usuario.id)
        self.assertEqual(atualizado.situacao, 'inativo')

    def test_cadastro_publico_morador_sucesso(self):
        """Testa o endpoint de auto-cadastro público de novos moradores."""
        from rest_framework.test import APIClient
        from aplicacoes.areas_risco.modelos import AreaRisco
        from aplicacoes.moradores.modelos import Morador

        area = AreaRisco.objects.create(
            nome="Encosta Teste",
            bairro="Bairro Teste",
            municipio="Maceió",
            delimitacao_geografica="Polígono teste",
            tipo_risco="Deslizamento",
            nivel_risco_atual="Médio",
            situacao="Ativa"
        )

        client = APIClient()
        dados = {
            'nome_completo': 'Novo Cidadão Cadastrado',
            'cpf': '444.555.666-77',
            'email': 'cidadao@exemplo.com',
            'celular': '(82) 98888-7777',
            'senha': 'SenhaSegura@2026',
            'perfil': 'morador',
            'area_risco_id': area.id,
            'logradouro': 'Rua dos Coqueiros, 50',
            'bairro': 'Bairro Teste'
        }
        resposta = client.post('/api/auth/cadastro/', dados, format='json')
        self.assertEqual(resposta.status_code, 201)
        self.assertIn('token_acesso', resposta.data)
        self.assertEqual(resposta.data['usuario']['cpf'], '444.555.666-77')

        # Verifica criação do morador correspondente
        morador = Morador.objects.filter(cpf='444.555.666-77').first()
        self.assertIsNotNone(morador)
        self.assertEqual(morador.area_risco.id, area.id)

    def test_bloqueio_cadastro_publico_perfil_administrativo(self):
        """Garante que novos usuários não podem se auto-cadastrar como administradores ou órgãos via rota pública geral."""
        from rest_framework.test import APIClient
        client = APIClient()
        dados = {
            'nome_completo': 'Tentativa Invasor',
            'cpf': '555.666.777-88',
            'email': 'invasor@fake.com',
            'celular': '(82) 99999-8888',
            'senha': 'SenhaInvasor@123',
            'perfil': 'administrador'
        }
        resposta = client.post('/api/auth/cadastro/', dados, format='json')
        self.assertEqual(resposta.status_code, 400)

    def test_cadastro_servidor_publico_sucesso(self):
        """Testa o endpoint de auto-cadastro para servidores do órgão responsável com 2FA."""
        from rest_framework.test import APIClient
        client = APIClient()
        dados = {
            'nome_completo': 'Capitão Oliveira - Defesa Civil',
            'cpf': '777.888.999-00',
            'email': 'capitao.oliveira@defesacivil.gov.br',
            'celular': '(82) 99111-2233',
            'senha': 'SenhaServidor@2026',
            'orgao_instituicao': 'Defesa Civil Municipal de Maceió',
            'cargo_funcao': 'Coordenador Operacional',
            'matricula_funcional': 'DC-2026-99'
        }
        resposta = client.post('/api/auth/cadastro-servidor/', dados, format='json')
        self.assertEqual(resposta.status_code, 201)
        self.assertIn('token_acesso', resposta.data)
        self.assertIn('segredo_2fa', resposta.data)
        self.assertEqual(resposta.data['usuario']['perfil'], 'orgao_responsavel')
        self.assertTrue(resposta.data['usuario']['segundo_fator_ativo'])

