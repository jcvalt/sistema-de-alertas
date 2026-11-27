"""
Serviços de Negócio de Gestão de Usuários e Autenticação (RF008, RS001)
Regras de negócio:
- Usuários NUNCA são excluídos; alternam situação entre ativo/inativo.
- Segundo fator (TOTP) obrigatório para emissão de alertas e perfil de órgão.
"""
from rest_framework.exceptions import ValidationError, AuthenticationFailed
from nucleo.autenticacao_jwt import ServicoTokenJWT
from .modelos import Usuario
from .repositorios import RepositorioUsuario


class ServicoUsuario:
    def __init__(self, repositorio: RepositorioUsuario = None):
        self._repositorio = repositorio or RepositorioUsuario()

    def cadastrar_usuario(self, dados: dict, autor: Usuario) -> Usuario:
        # Perfis de órgão só podem ser criados por administrador autenticado (RF008)
        perfil = dados.get('perfil')
        if perfil in ('orgao_responsavel', 'administrador') and (not autor or autor.perfil != 'administrador'):
            raise ValidationError("Apenas administradores podem cadastrar perfis de órgão responsável ou administradores.")

        cpf = dados.get('cpf')
        if self._repositorio.obter_por_cpf(cpf):
            raise ValidationError(f"Já existe um usuário cadastrado com o CPF {cpf}.")

        email = dados.get('email')
        if self._repositorio.obter_por_email(email):
            raise ValidationError(f"Já existe um usuário cadastrado com o e-mail {email}.")

        senha = dados.pop('senha', 'Senha@123')
        usuario = Usuario(**dados)
        usuario.definir_senha(senha)

        # Se for órgão responsável, ativa obrigatoriamente segundo fator (RS001)
        if perfil == 'orgao_responsavel':
            usuario.gerar_segredo_totp()

        return self._repositorio.salvar(usuario)

    def autenticar(self, identificador: str, senha_plana: str) -> dict:
        """Autentica usuário por CPF (formatado ou não) ou E-mail."""
        identificador = identificador.strip()
        usuario = self._repositorio.obter_por_cpf(identificador) or self._repositorio.obter_por_email(identificador)
        if not usuario:
            # Tenta converter CPF apenas numérico para o formato XXX.XXX.XXX-XX
            import re
            digitos = re.sub(r'\D', '', identificador)
            if len(digitos) == 11:
                cpf_formatado = f"{digitos[0:3]}.{digitos[3:6]}.{digitos[6:9]}-{digitos[9:11]}"
                usuario = self._repositorio.obter_por_cpf(cpf_formatado)

        if not usuario or not usuario.verificar_senha(senha_plana):
            raise AuthenticationFailed("Identificador ou senha incorretos.")

        if usuario.situacao != 'ativo':
            raise AuthenticationFailed("Este usuário está inativo. Contate o administrador.")

        # Se for órgão responsável e tiver 2FA ativo, exige passo TOTP (RS001)
        if usuario.perfil == 'orgao_responsavel' and usuario.segundo_fator_ativo:
            token_temporario = ServicoTokenJWT.gerar_token(usuario.id, usuario.perfil, segundo_fator_validado=False)
            return {
                'requer_segundo_fator': True,
                'token_temporario': token_temporario,
                'usuario': {
                    'id': usuario.id,
                    'nome_completo': usuario.nome_completo,
                    'perfil': usuario.perfil,
                    'orgao_instituicao': usuario.orgao_instituicao
                }
            }

        # Token completo
        token_acesso = ServicoTokenJWT.gerar_token(usuario.id, usuario.perfil, segundo_fator_validado=True)
        return {
            'requer_segundo_fator': False,
            'token_acesso': token_acesso,
            'usuario': {
                'id': usuario.id,
                'nome_completo': usuario.nome_completo,
                'cpf': usuario.cpf,
                'email': usuario.email,
                'perfil': usuario.perfil,
                'orgao_instituicao': usuario.orgao_instituicao,
                'segundo_fator_ativo': usuario.segundo_fator_ativo
            }
        }

    def validar_segundo_fator(self, token_temporario: str, codigo_totp: str) -> dict:
        """Valida o código de dois fatores (TOTP) e libera o token de acesso pleno (RS001)."""
        carga = ServicoTokenJWT.decodificar_token(token_temporario)
        usuario_id = carga.get('usuario_id')
        usuario = self._repositorio.obter_por_id(usuario_id)

        if not usuario or not usuario.verificar_codigo_totp(codigo_totp):
            raise ValidationError("Código de dois fatores inválido ou expirado.")

        token_acesso = ServicoTokenJWT.gerar_token(usuario.id, usuario.perfil, segundo_fator_validado=True)
        return {
            'token_acesso': token_acesso,
            'usuario': {
                'id': usuario.id,
                'nome_completo': usuario.nome_completo,
                'cpf': usuario.cpf,
                'email': usuario.email,
                'perfil': usuario.perfil,
                'orgao_instituicao': usuario.orgao_instituicao,
                'segundo_fator_ativo': True
            }
        }

    def alternar_situacao(self, usuario_id: int) -> Usuario:
        """Inativa ou reativa usuário (Regra: usuários nunca são excluídos)."""
        usuario = self._repositorio.obter_por_id(usuario_id)
        if not usuario:
            raise ValidationError("Usuário não encontrado.")

        usuario.situacao = 'inativo' if usuario.situacao == 'ativo' else 'ativo'
        return self._repositorio.salvar(usuario)
