"""
Serializadores do Módulo de Orientações de Prevenção (RF006)
"""
from rest_framework import serializers
from .modelos import OrientacaoPrevencao


class SerializadorOrientacaoPrevencao(serializers.ModelSerializer):
    nome_area = serializers.ReadOnlyField(source='area_risco.nome')
    nome_publicador = serializers.ReadOnlyField(source='publicado_por.nome_completo')

    class Meta:
        model = OrientacaoPrevencao
        fields = [
            'id',
            'titulo',
            'conteudo',
            'categoria',
            'area_risco',
            'nome_area',
            'ordem_exibicao',
            'publicado_por',
            'nome_publicador',
            'criado_em',
        ]
        read_only_fields = ['id', 'publicado_por', 'nome_publicador', 'criado_em']
