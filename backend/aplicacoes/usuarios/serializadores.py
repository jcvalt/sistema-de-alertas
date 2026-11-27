"""
Serializadores do Módulo de Usuários (RF008, RS001)
"""
import re
from rest_framework import serializers
from .modelos import Usuario


def formatar_e_validar_cpf(valor: str) -> str:
    """
    Remove caracteres não numéricos e formata o CPF no padrão oficial 000.000.000-00 (RF001, RF008).
    Valida obrigatoriedade de 11 dígitos numéricos.
    """
    if not valor:
        raise serializers.ValidationError("O CPF é obrigatório.")
    digitos = re.sub(r'\D', '', str(valor))
    if len(digitos) != 11:
        raise serializers.ValidationError("O CPF deve conter exatamente 11 dígitos no formato 000.000.000-00.")
    return f"{digitos[0:3]}.{digitos[3:6]}.{digitos[6:9]}-{digitos[9:11]}"


class SerializadorUsuario(serializers.ModelSerializer):
    senha = serializers.CharField(write_only=True, required=False)

    class Meta:
        model = Usuario
        fields = [
            'id',
            'nome_completo',
            'cpf',
            'email',
            'celular',
            'perfil',
            'orgao_instituicao',
            'situacao',
            'segundo_fator_ativo',
            'criado_em',
            'atualizado_em',
            'senha',
        ]
        read_only_fields = ['id', 'criado_em', 'atualizado_em']

    def validate_cpf(self, valor):
        return formatar_e_validar_cpf(valor)

    def validate(self, dados):
        perfil = dados.get('perfil', getattr(self.instance, 'perfil', None))
        orgao = dados.get('orgao_instituicao', getattr(self.instance, 'orgao_instituicao', None))
        if perfil == 'orgao_responsavel' and not orgao:
            raise serializers.ValidationError({
                'orgao_instituicao': "O campo 'órgão/instituição' é obrigatório para perfis de órgão responsável."
            })
        return dados


class SerializadorLogin(serializers.Serializer):
    identificador = serializers.CharField(required=True, help_text="CPF ou E-mail")
    senha = serializers.CharField(required=True, write_only=True)


class SerializadorValidacaoTOTP(serializers.Serializer):
    token_temporario = serializers.CharField(required=True)
    codigo_totp = serializers.CharField(required=True, max_length=6, min_length=6)


class SerializadorCadastroPublico(serializers.Serializer):
    nome_completo = serializers.CharField(max_length=255)
    cpf = serializers.CharField(max_length=14)
    email = serializers.EmailField()
    celular = serializers.CharField(max_length=20)
    senha = serializers.CharField(write_only=True, min_length=6)
    perfil = serializers.CharField(default='morador')
    
    # Dados de endereço e perfil de morador (opcionais no cadastro)
    cep = serializers.CharField(max_length=9, required=False, default='57000-000')
    logradouro = serializers.CharField(max_length=255, required=False, default='Rua das Acácias')
    numero = serializers.CharField(max_length=20, required=False, default='100')
    bairro = serializers.CharField(max_length=150, required=False, default='Pinheiro')
    municipio = serializers.CharField(max_length=150, required=False, default='Maceió')
    estado = serializers.CharField(max_length=2, required=False, default='AL')
    area_risco_id = serializers.IntegerField(required=False, allow_null=True, default=None)
    quantidade_pessoas_residencia = serializers.IntegerField(required=False, default=1)
    possui_cadeirante = serializers.BooleanField(required=False, default=False)
    quantidade_cadeirantes = serializers.IntegerField(required=False, default=0)
    possui_necessidade_especial = serializers.BooleanField(required=False, default=False)

    def validate_cpf(self, valor):
        return formatar_e_validar_cpf(valor)

    def validate_senha(self, valor):
        if not valor or len(valor) < 6:
            raise serializers.ValidationError("A senha deve conter no mínimo 6 caracteres.")
        return valor

    def validate_perfil(self, valor):
        if valor in ('orgao_responsavel', 'administrador'):
            raise serializers.ValidationError(
                "Perfis de Órgão Responsável e Administrador só podem ser cadastrados pela Administração."
            )
        return valor


class SerializadorCadastroServidor(serializers.Serializer):
    nome_completo = serializers.CharField(max_length=255)
    cpf = serializers.CharField(max_length=14)
    email = serializers.EmailField()
    celular = serializers.CharField(max_length=20)
    senha = serializers.CharField(write_only=True, min_length=6)
    orgao_instituicao = serializers.CharField(max_length=255, required=True)
    cargo_funcao = serializers.CharField(max_length=150, required=False, default='Agente de Defesa Civil')
    matricula_funcional = serializers.CharField(max_length=50, required=False, default='')

    def validate_cpf(self, valor):
        return formatar_e_validar_cpf(valor)

    def validate_senha(self, valor):
        if not valor or len(valor) < 6:
            raise serializers.ValidationError("A senha deve conter no mínimo 6 caracteres.")
        return valor

    def validate_orgao_instituicao(self, valor):
        if not valor or not valor.strip():
            raise serializers.ValidationError("O órgão ou instituição de atuação é obrigatório.")
        return valor.strip()

