"""
Módulo de Permissões de Acesso (RF008, RS001, RS003)
Controles granulares de autorização baseados nos perfis do sistema e na autenticação de dois fatores.
"""
from rest_framework.permissions import BasePermission, SAFE_METHODS


class PermissaoOrgaoResponsavel(BasePermission):
    """
    Permissão que restringe o acesso exclusivamente a usuários com perfil 'orgao_responsavel'.
    Exige validação do segundo fator (TOTP) caso esteja ativo (RS001).
    """

    def has_permission(self, request, view):
        usuario = request.user
        if not usuario or not usuario.is_authenticated:
            return False

        if usuario.perfil != 'orgao_responsavel':
            return False

        # Se possui segundo fator ativo no cadastro, deve estar validado no token JWT (RS001)
        if usuario.segundo_fator_ativo:
            return getattr(request, 'segundo_fator_validado', False)

        return True


class PermissaoAdministrador(BasePermission):
    """Permissão exclusiva para usuários com perfil 'administrador' (RF008)."""

    def has_permission(self, request, view):
        usuario = request.user
        return bool(usuario and usuario.is_authenticated and usuario.perfil == 'administrador')


class PermissaoMorador(BasePermission):
    """Permissão exclusiva para usuários com perfil 'morador' (RF001, RF004)."""

    def has_permission(self, request, view):
        usuario = request.user
        return bool(usuario and usuario.is_authenticated and usuario.perfil == 'morador')


class PermissaoOrgaoOuAdministrador(BasePermission):
    """Permite acesso tanto a órgão responsável quanto a administrador."""

    def has_permission(self, request, view):
        usuario = request.user
        if not usuario or not usuario.is_authenticated:
            return False
        return usuario.perfil in ('orgao_responsavel', 'administrador')


class PermissaoOrgaoEdicaoMoradorLeitura(BasePermission):
    """
    Permite leitura (GET) para moradores e edição/criação apenas para o órgão responsável.
    Aplicado em Ações (RF005) e Prevenção (RF006).
    """

    def has_permission(self, request, view):
        usuario = request.user
        if not usuario or not usuario.is_authenticated:
            return False

        if request.method in SAFE_METHODS:
            return True

        return usuario.perfil in ('orgao_responsavel', 'administrador')
