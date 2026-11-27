"""
Serializadores do Módulo de Ocorrências (RF004, RS004)
"""
from rest_framework import serializers
from .modelos import Ocorrencia


class SerializadorCriacaoOcorrencia(serializers.ModelSerializer):
    class Meta:
        model = Ocorrencia
        fields = [
            'id',
            'tipo',
            'localizacao',
            'descricao',
            'foto',
        ]


class SerializadorOcorrencia(serializers.ModelSerializer):
    morador_nome = serializers.ReadOnlyField(source='morador.nome_completo')
    morador_area = serializers.ReadOnlyField(source='morador.area_risco.nome')
    foto_url = serializers.SerializerMethodField()
    data_formatada = serializers.SerializerMethodField()

    class Meta:
        model = Ocorrencia
        fields = [
            'id',
            'morador',
            'morador_nome',
            'morador_area',
            'tipo',
            'localizacao',
            'descricao',
            'foto_url',
            'data_hora_registro',
            'data_formatada',
            'situacao',
            'parecer_orgao',
            'atualizado_em',
        ]
        read_only_fields = [
            'id',
            'morador',
            'data_hora_registro',
            'data_formatada',
            'atualizado_em',
        ]

    def get_foto_url(self, obj) -> str:
        if obj.foto:
            request = self.context.get('request')
            if request:
                return request.build_absolute_uri(obj.foto.url)
            return obj.foto.url
        return None

    def get_data_formatada(self, obj) -> str:
        if obj.data_hora_registro:
            return obj.data_hora_registro.strftime('%d/%m/%Y %H:%M')
        return ""


class SerializadorAlterarSituacaoOcorrencia(serializers.Serializer):
    situacao = serializers.ChoiceField(choices=Ocorrencia.SITUACOES)
    parecer_orgao = serializers.CharField(required=False, allow_blank=True)
