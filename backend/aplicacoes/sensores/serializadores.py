"""
Serializadores do Módulo de Sensores (RF007)
"""
from rest_framework import serializers
from .modelos import SensorMonitoramento, LeituraSensor, AvisoSensor


class SerializadorSensorMonitoramento(serializers.ModelSerializer):
    nome_area = serializers.ReadOnlyField(source='area_risco.nome')

    class Meta:
        model = SensorMonitoramento
        fields = [
            'id',
            'identificacao',
            'tipo_sensor',
            'area_risco',
            'nome_area',
            'limite_referencia_maximo',
            'unidade_medida',
            'situacao',
            'criado_em',
        ]
        read_only_fields = ['id', 'criado_em']


class SerializadorEntradaLeitura(serializers.Serializer):
    """
    Endpoint genérico para recepção de telemetria de sensores (RF007).
    """
    identificacao_sensor = serializers.CharField(required=True)
    valor_lido = serializers.DecimalField(max_digits=10, decimal_places=2, required=True)


class SerializadorLeituraSensor(serializers.ModelSerializer):
    identificacao_sensor = serializers.ReadOnlyField(source='sensor.identificacao')

    class Meta:
        model = LeituraSensor
        fields = [
            'id',
            'sensor',
            'identificacao_sensor',
            'valor_lido',
            'data_hora_leitura',
            'limite_excedido',
        ]


class SerializadorAvisoSensor(serializers.ModelSerializer):
    identificacao_sensor = serializers.ReadOnlyField(source='sensor.identificacao')
    tipo_sensor = serializers.ReadOnlyField(source='sensor.tipo_sensor')
    nome_area = serializers.ReadOnlyField(source='sensor.area_risco.nome')
    valor_lido = serializers.ReadOnlyField(source='leitura.valor_lido')
    limite = serializers.ReadOnlyField(source='sensor.limite_referencia_maximo')
    unidade = serializers.ReadOnlyField(source='sensor.unidade_medida')

    class Meta:
        model = AvisoSensor
        fields = [
            'id',
            'sensor',
            'identificacao_sensor',
            'tipo_sensor',
            'nome_area',
            'leitura',
            'valor_lido',
            'limite',
            'unidade',
            'data_hora_aviso',
            'descricao_aviso',
            'situacao',
            'avaliado_por',
            'data_hora_avaliacao',
        ]


class SerializadorAvaliarAviso(serializers.Serializer):
    situacao = serializers.ChoiceField(choices=AvisoSensor.SITUACOES)
