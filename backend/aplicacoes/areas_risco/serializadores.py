"""
Serializadores do Módulo de Áreas de Risco (RF002)
"""
from rest_framework import serializers
from .modelos import AreaRisco


class SerializadorAreaRisco(serializers.ModelSerializer):
    class Meta:
        model = AreaRisco
        fields = [
            'id',
            'nome',
            'bairro',
            'municipio',
            'delimitacao_geografica',
            'tipo_risco',
            'nivel_risco_atual',
            'situacao',
            'criado_em',
            'atualizado_em',
        ]
        read_only_fields = ['id', 'criado_em', 'atualizado_em']
