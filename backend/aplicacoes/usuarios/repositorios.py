"""
Módulo de Repositório de Usuários (RF008)
Camada de acesso a dados isolada (POO).
"""
from typing import Optional, List
from .modelos import Usuario


class RepositorioUsuario:
    """Repositório de acesso ao banco de dados para a entidade Usuario."""

    def obter_por_id(self, usuario_id: int) -> Optional[Usuario]:
        return Usuario.objects.filter(id=usuario_id).first()

    def obter_por_cpf(self, cpf: str) -> Optional[Usuario]:
        return Usuario.objects.filter(cpf=cpf).first()

    def obter_por_email(self, email: str) -> Optional[Usuario]:
        return Usuario.objects.filter(email=email).first()

    def listar_todos(self) -> List[Usuario]:
        return list(Usuario.objects.all())

    def salvar(self, usuario: Usuario) -> Usuario:
        usuario.save()
        return usuario
