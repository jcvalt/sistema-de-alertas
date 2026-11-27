"""
Módulo de Autenticação JWT (RF008, RS001)
Responsável por geração, validação de tokens JWT e integração com Django REST Framework.
"""
from datetime import datetime, timedelta, timezone
import jwt
from django.conf import settings
from rest_framework.authentication import BaseAuthentication
from rest_framework.exceptions import AuthenticationFailed


class ServicoTokenJWT:
    """Serviço POO para gerenciamento de tokens JWT."""

    @staticmethod
    def gerar_token(usuario_id: int, perfil: str, segundo_fator_validado: bool = False) -> str:
        """Gera um token JWT com expiração e claims de perfil e segundo fator."""
        expiracao = datetime.now(timezone.utc) + timedelta(minutes=settings.JWT_EXPIRACAO_MINUTOS)
        carga = {
            'usuario_id': usuario_id,
            'perfil': perfil,
            'segundo_fator_validado': segundo_fator_validado,
            'exp': expiracao,
            'iat': datetime.now(timezone.utc),
        }
        return jwt.encode(carga, settings.JWT_CHAVE_ASSINATURA, algorithm='HS256')

    @staticmethod
    def decodificar_token(token: str) -> dict:
        """Decodifica e valida o token JWT."""
        try:
            return jwt.decode(token, settings.JWT_CHAVE_ASSINATURA, algorithms=['HS256'])
        except jwt.ExpiredSignatureError:
            raise AuthenticationFailed("O token de autenticação expirou. Faça login novamente.")
        except jwt.InvalidTokenError:
            raise AuthenticationFailed("Token de autenticação inválido.")


class AutenticacaoJWT(BaseAuthentication):
    """Classe de autenticação para DRF compatível com o modelo de Usuário customizado."""

    def authenticate(self, request):
        cabecalho_auth = request.headers.get('Authorization')
        if not cabecalho_auth:
            return None

        partes = cabecalho_auth.split(' ')
        if len(partes) != 2 or partes[0].lower() != 'bearer':
            return None

        token = partes[1]
        carga = ServicoTokenJWT.decodificar_token(token)
        usuario_id = carga.get('usuario_id')

        from aplicacoes.usuarios.modelos import Usuario
        try:
            usuario = Usuario.objects.get(id=usuario_id, situacao='ativo')
        except Usuario.DoesNotExist:
            raise AuthenticationFailed("Usuário não encontrado ou inativo.")

        # Anexa informações de sessão temporárias
        request.segundo_fator_validado = carga.get('segundo_fator_validado', False)
        return (usuario, token)
