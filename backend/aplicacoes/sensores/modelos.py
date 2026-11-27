"""
Modelos do Módulo de Integração com Sensores de Monitoramento (RF007, Tópico 3 da Ata)
Regras de negócio:
- O tipo de sensor é um campo de texto livre (Tópico 3 da Ata pendente; não inventar tipos fechados).
- Leituras acima do limite de referência geram AVISO ao órgão responsável.
- O sensor NÃO dispara alertas públicos automaticamente; o órgão responsável avalia e decide (RF003).
"""
from django.db import models


class SensorMonitoramento(models.Model):
    SITUACOES = [
        ('Ativo', 'Ativo'),
        ('Inativo', 'Inativo'),
    ]

    identificacao = models.CharField(
        max_length=100,
        unique=True,
        verbose_name='Identificação / Código do Sensor'
    )
    # Tópico 3 da Ata: Tipo modelado como texto livre
    tipo_sensor = models.CharField(
        max_length=150,
        verbose_name='Tipo do Sensor (Texto Livre)'
    )
    area_risco = models.ForeignKey(
        'areas_risco.AreaRisco',
        on_delete=models.RESTRICT,
        related_name='sensores',
        verbose_name='Área de Risco Vinculada'
    )
    limite_referencia_maximo = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        verbose_name='Limite de Referência Máximo para Aviso'
    )
    unidade_medida = models.CharField(max_length=30, verbose_name='Unidade de Medida')
    situacao = models.CharField(
        max_length=30,
        choices=SITUACOES,
        default='Ativo',
        verbose_name='Situação do Sensor'
    )
    criado_em = models.DateTimeField(auto_now_add=True, verbose_name='Criado em')

    class Meta:
        db_table = 'sensor_monitoramento'
        verbose_name = 'Sensor de Monitoramento'
        verbose_name_plural = 'Sensores de Monitoramento'
        ordering = ['identificacao']

    def __str__(self):
        return f"{self.identificacao} ({self.tipo_sensor}) - {self.area_risco.nome}"


class LeituraSensor(models.Model):
    sensor = models.ForeignKey(
        SensorMonitoramento,
        on_delete=models.CASCADE,
        related_name='leituras',
        verbose_name='Sensor'
    )
    valor_lido = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='Valor Lido')
    data_hora_leitura = models.DateTimeField(auto_now_add=True, verbose_name='Data e Hora da Leitura')
    limite_excedido = models.BooleanField(default=False, verbose_name='Limite Excedido')

    class Meta:
        db_table = 'leitura_sensor'
        verbose_name = 'Leitura do Sensor'
        verbose_name_plural = 'Leituras dos Sensores'
        ordering = ['-data_hora_leitura']

    def __str__(self):
        return f"{self.sensor.identificacao}: {self.valor_lido} {self.sensor.unidade_medida}"


class AvisoSensor(models.Model):
    """
    Aviso gerado internamente ao órgão responsável quando o limite é excedido (RF007).
    """
    SITUACOES = [
        ('Pendente', 'Pendente'),
        ('Avaliado', 'Avaliado'),
        ('Descartado', 'Descartado'),
    ]

    sensor = models.ForeignKey(
        SensorMonitoramento,
        on_delete=models.CASCADE,
        related_name='avisos',
        verbose_name='Sensor'
    )
    leitura = models.ForeignKey(
        LeituraSensor,
        on_delete=models.CASCADE,
        related_name='avisos_gerados',
        verbose_name='Leitura Crítica'
    )
    data_hora_aviso = models.DateTimeField(auto_now_add=True, verbose_name='Data e Hora do Aviso')
    descricao_aviso = models.TextField(verbose_name='Descrição do Aviso')
    situacao = models.CharField(
        max_length=30,
        choices=SITUACOES,
        default='Pendente',
        verbose_name='Situação do Aviso'
    )
    avaliado_por = models.ForeignKey(
        'usuarios.Usuario',
        on_delete=models.RESTRICT,
        null=True,
        blank=True,
        verbose_name='Avaliado por'
    )
    data_hora_avaliacao = models.DateTimeField(null=True, blank=True, verbose_name='Data e Hora da Avaliação')

    class Meta:
        db_table = 'aviso_sensor'
        verbose_name = 'Aviso de Sensor'
        verbose_name_plural = 'Avisos de Sensores'
        ordering = ['-data_hora_aviso']

    def __str__(self):
        return f"Aviso #{self.id} - {self.sensor.identificacao} ({self.situacao})"
