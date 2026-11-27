"""
Serializadores do Módulo de Alertas (RF003, RS001)
"""
from rest_framework import serializers
from .modelos import Alerta, EntregaAlerta


class SerializadorEmissaoAlerta(serializers.ModelSerializer):
    class Meta:
        model = Alerta
        fields = [
            'id',
            'nivel',
            'gravidade',
            'area_risco',
            'localizacao_especifica',
            'descricao_orientacoes',
        ]


class SerializadorAlerta(serializers.ModelSerializer):
    area_nome = serializers.ReadOnlyField(source='area_risco.nome')
    autor_nome = serializers.ReadOnlyField(source='autor.nome_completo')
    orgao_nome = serializers.ReadOnlyField(source='autor.orgao_instituicao')
    hora_formatada = serializers.SerializerMethodField()

    class Meta:
        model = Alerta
        fields = [
            'id',
            'nivel',
            'gravidade',
            'area_risco',
            'area_nome',
            'localizacao_especifica',
            'descricao_orientacoes',
            'data_hora_emissao',
            'hora_formatada',
            'autor',
            'autor_nome',
            'orgao_nome',
            'situacao',
            'data_hora_encerramento',
            'total_moradores_notificados',
        ]
        read_only_fields = [
            'id',
            'data_hora_emissao',
            'situacao',
            'data_hora_encerramento',
            'total_moradores_notificados',
        ]

    def get_hora_formatada(self, obj) -> str:
        if obj.data_hora_emissao:
            return obj.data_hora_emissao.strftime('%d/%m/%Y %H:%M')
        return ""


class SerializadorEntregaAlerta(serializers.ModelSerializer):
    morador_nome = serializers.ReadOnlyField(source='morador.nome_completo')

    class Meta:
        model = EntregaAlerta
        fields = [
            'id',
            'alerta',
            'morador',
            'morador_nome',
            'canal',
            'status',
            'tentativas',
            'data_hora_envio',
            'data_hora_entrega',
            'mensagem_erro',
        ]
