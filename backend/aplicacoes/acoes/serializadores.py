"""
Serializadores do Módulo de Ações e Notícias (RF005)
"""
from rest_framework import serializers
from .modelos import AcaoPublica


class SerializadorAcaoPublica(serializers.ModelSerializer):
    nome_area = serializers.SerializerMethodField()
    nome_publicador = serializers.ReadOnlyField(source='publicado_por.nome_completo')
    data_formatada = serializers.SerializerMethodField()

    class Meta:
        model = AcaoPublica
        fields = [
            'id',
            'titulo',
            'texto',
            'data_publicacao',
            'data_formatada',
            'area_risco',
            'nome_area',
            'tipo',
            'publicado_por',
            'nome_publicador',
        ]
        read_only_fields = ['id', 'data_publicacao', 'data_formatada', 'publicado_por', 'nome_publicador']

    def get_nome_area(self, obj) -> str:
        if obj.area_risco:
            return obj.area_risco.nome
        return "Todas as áreas"

    def get_data_formatada(self, obj) -> str:
        if obj.data_publicacao:
            return obj.data_publicacao.strftime('%d/%m/%Y')
        return ""
