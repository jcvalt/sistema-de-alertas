"""
Serializadores do Módulo de Moradores (RF001, RF009, RS002, RS005)
"""
from rest_framework import serializers
from .modelos import Morador, HistoricoMorador


class SerializadorMorador(serializers.ModelSerializer):
    descricao_necessidade_especial = serializers.CharField(
        required=False,
        allow_blank=True,
        write_only=False
    )
    endereco_completo = serializers.ReadOnlyField(source='endereco_formatado')
    nome_area_risco = serializers.ReadOnlyField(source='area_risco.nome')

    class Meta:
        model = Morador
        fields = [
            'id',
            'usuario',
            'cpf',
            'nome_completo',
            'celular',
            'cep',
            'logradouro',
            'numero',
            'bairro',
            'municipio',
            'estado',
            'complemento',
            'endereco_completo',
            'area_risco',
            'nome_area_risco',
            'quantidade_pessoas_residencia',
            'relacao_pessoas_residencia',
            'possui_cadeirante',
            'quantidade_cadeirantes',
            'possui_necessidade_especial',
            'descricao_necessidade_especial',
            'data_cadastro',
            'data_ultima_atualizacao',
        ]
        read_only_fields = ['id', 'cpf', 'data_cadastro', 'data_ultima_atualizacao']

    def to_representation(self, instance):
        dados = super().to_representation(instance)
        # Recupera valor descriptografado de forma transparente (RS002)
        dados['descricao_necessidade_especial'] = instance.descricao_necessidade_especial
        return dados


class SerializadorMoradorConsultaEmergencia(serializers.ModelSerializer):
    """
    Serializador específico para a tabela da consulta de emergência do painel do órgão (RF009, RS005).
    Formata campos de cadeirante, necessidades especiais e data exatamente como no protótipo.
    """
    endereco = serializers.ReadOnlyField(source='endereco_formatado')
    pessoas = serializers.ReadOnlyField(source='quantidade_pessoas_residencia')
    cadeirante = serializers.SerializerMethodField()
    doente_especial = serializers.SerializerMethodField()
    atualizado = serializers.SerializerMethodField()

    class Meta:
        model = Morador
        fields = [
            'id',
            'nome_completo',
            'endereco',
            'pessoas',
            'cadeirante',
            'doente_especial',
            'atualizado',
            'area_risco_id',
        ]

    def get_cadeirante(self, obj) -> str:
        if obj.possui_cadeirante:
            qtd = obj.quantidade_cadeirantes or 1
            return f"Sim ({qtd})"
        return "Não"

    def get_doente_especial(self, obj) -> str:
        if obj.possui_necessidade_especial:
            detalhe = obj.descricao_necessidade_especial
            if detalhe:
                return f"Sim – {detalhe}"
            return "Sim"
        return "Não"

    def get_atualizado(self, obj) -> str:
        # Formata data para dd/mm/aaaa conforme visual do protótipo
        if obj.data_ultima_atualizacao:
            return obj.data_ultima_atualizacao.strftime('%d/%m/%Y')
        return obj.data_cadastro.strftime('%d/%m/%Y')


class SerializadorHistoricoMorador(serializers.ModelSerializer):
    nome_autor = serializers.ReadOnlyField(source='autor.nome_completo')

    class Meta:
        model = HistoricoMorador
        fields = [
            'id',
            'morador',
            'autor',
            'nome_autor',
            'data_hora',
            'campo_alterado',
            'valor_anterior',
            'valor_novo',
            'justificativa',
        ]
