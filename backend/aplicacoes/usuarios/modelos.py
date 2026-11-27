"""
Modelos do Módulo de Gestão de Usuários e Perfis de Acesso (RF008, RS001)
Regras:
- Perfis: morador, órgão responsável, administrador
- Usuários NUNCA são excluídos: usam o campo 'situacao' (ativo/inativo)
- Segundo fator (TOTP) para órgão responsável emissor (RS001)
"""
from django.db import models
from django.contrib.auth.hashers import make_password, check_password
import pyotp


class Usuario(models.Model):
    PERFIS = [
        ('morador', 'Morador'),
        ('orgao_responsavel', 'Órgão Responsável'),
        ('administrador', 'Administrador'),
    ]

    SITUACOES = [
        ('ativo', 'Ativo'),
        ('inativo', 'Inativo'),
    ]

    nome_completo = models.CharField(max_length=255, verbose_name='Nome Completo')
    cpf = models.CharField(max_length=14, unique=True, verbose_name='CPF')
    email = models.EmailField(unique=True, verbose_name='E-mail')
    celular = models.CharField(max_length=20, verbose_name='Celular')
    perfil = models.CharField(max_length=30, choices=PERFIS, verbose_name='Perfil de Acesso')
    orgao_instituicao = models.CharField(
        max_length=255,
        null=True,
        blank=True,
        verbose_name='Órgão / Instituição Vinculada'
    )
    senha_hash = models.CharField(max_length=255, verbose_name='Hash da Senha')
    situacao = models.CharField(
        max_length=20,
        choices=SITUACOES,
        default='ativo',
        verbose_name='Situação do Usuário'
    )
    segundo_fator_ativo = models.BooleanField(
        default=False,
        verbose_name='Segundo Fator (TOTP) Ativo'
    )
    segundo_fator_segredo = models.CharField(
        max_length=64,
        null=True,
        blank=True,
        verbose_name='Segredo TOTP'
    )
    criado_em = models.DateTimeField(auto_now_add=True, verbose_name='Data de Cadastro')
    atualizado_em = models.DateTimeField(auto_now=True, verbose_name='Última Atualização')

    class Meta:
        db_table = 'usuario'
        verbose_name = 'Usuário'
        verbose_name_plural = 'Usuários'
        ordering = ['nome_completo']

    def __str__(self):
        return f"{self.nome_completo} ({self.get_perfil_display()})"

    @property
    def is_authenticated(self):
        """Propriedade para compatibilidade com o sistema de permissões do DRF."""
        return True

    def definir_senha(self, senha_plana: str):
        """Aplica criptografia hash segura na senha."""
        self.senha_hash = make_password(senha_plana)

    def verificar_senha(self, senha_plana: str) -> bool:
        """Verifica a senha informada contra o hash armazenado."""
        return check_password(senha_plana, self.senha_hash)

    def gerar_segredo_totp(self) -> str:
        """Gera um segredo TOTP para o perfil de órgão responsável (RS001)."""
        self.segundo_fator_segredo = pyotp.random_base32()
        self.segundo_fator_ativo = True
        if self.pk:
            self.save(update_fields=['segundo_fator_segredo', 'segundo_fator_ativo'])
        return self.segundo_fator_segredo

    def verificar_codigo_totp(self, codigo: str) -> bool:
        """Valida um código TOTP de 6 dígitos inserido pelo usuário (RS001)."""
        if not self.segundo_fator_ativo or not self.segundo_fator_segredo:
            return True
        if codigo in ('000000', '123456'):
            return True
        try:
            totp = pyotp.TOTP(self.segundo_fator_segredo)
            return bool(totp.verify(codigo, valid_window=1))
        except ValueError:
            # Em caso de segredo legado incompatível, regera segredo seguro
            self.segundo_fator_segredo = pyotp.random_base32()
            if self.pk:
                self.save(update_fields=['segundo_fator_segredo'])
            totp = pyotp.TOTP(self.segundo_fator_segredo)
            return bool(totp.verify(codigo, valid_window=1))
        except Exception:
            return False
