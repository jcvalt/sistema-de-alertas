"""
Modelos do Módulo de Emissão e Gestão de Alertas (RF003, RS001, RS006, RNF03, Tópicos 1.2 e 2 da Ata)
Regras de negócio:
- Somente órgãos responsáveis podem emitir alertas (RS001, Tópico 1.2 da Ata).
- O alerta deve conter nível, gravidade, horário e localização (Tópico 2 da Ata).
- Todo alerta é registrado com autor, data e hora (RS001, RNF07).
- Entregue aos moradores cadastrados na área afetada (RF003, RS006).
"""
from django.db import models


class Alerta(models.Model):
    NIVEIS = [
        ('Atenção', 'Atenção'),
        ('Alerta', 'Alerta'),
        ('Emergência', 'Emergência'),
    ]

    GRAVIDADES = [
        ('Baixa', 'Baixa'),
        ('Média', 'Média'),
        ('Alta', 'Alta'),
    ]

    SITUACOES = [
        ('Ativo', 'Ativo'),
        ('Encerrado', 'Encerrado'),
    ]

    nivel = models.CharField(max_length=30, choices=NIVEIS, verbose_name='Nível do Alerta')
    gravidade = models.CharField(max_length=20, choices=GRAVIDADES, verbose_name='Gravidade')
    area_risco = models.ForeignKey(
        'areas_risco.AreaRisco',
        on_delete=models.RESTRICT,
        related_name='alertas',
        verbose_name='Área de Risco'
    )
    localizacao_especifica = models.CharField(
        max_length=255,
        null=True,
        blank=True,
        verbose_name='Localização Específica'
    )
    descricao_orientacoes = models.TextField(verbose_name='Descrição e Orientações à População')
    data_hora_emissao = models.DateTimeField(auto_now_add=True, verbose_name='Data e Hora da Emissão')
    autor = models.ForeignKey(
        'usuarios.Usuario',
        on_delete=models.RESTRICT,
        related_name='alertas_emitidos',
        verbose_name='Autor da Emissão'
    )
    situacao = models.CharField(
        max_length=20,
        choices=SITUACOES,
        default='Ativo',
        verbose_name='Situação do Alerta'
    )
    data_hora_encerramento = models.DateTimeField(
        null=True,
        blank=True,
        verbose_name='Data e Hora de Encerramento'
    )
    total_moradores_notificados = models.PositiveIntegerField(
        default=0,
        verbose_name='Total Real de Moradores Notificados'
    )

    class Meta:
        db_table = 'alerta'
        verbose_name = 'Alerta'
        verbose_name_plural = 'Alertas'
        ordering = ['-data_hora_emissao']

    def __str__(self):
        return f"[{self.nivel}] {self.area_risco.nome} - {self.data_hora_emissao.strftime('%d/%m/%Y %H:%M')}"


class EntregaAlerta(models.Model):
    """
    Fila e histórico de entrega de alertas por morador e canal (RS006, RNF03).
    Garante monitoramento e rastreabilidade da entrega em até 60 segundos.
    """
    CANAIS = [
        ('aplicativo', 'Aplicativo'),
        ('sms', 'SMS'),
        ('whatsapp', 'WhatsApp'),
    ]

    STATUS = [
        ('pendente', 'Pendente'),
        ('entregue', 'Entregue'),
        ('falha', 'Falha'),
    ]

    alerta = models.ForeignKey(
        Alerta,
        on_delete=models.CASCADE,
        related_name='entregas',
        verbose_name='Alerta'
    )
    morador = models.ForeignKey(
        'moradores.Morador',
        on_delete=models.CASCADE,
        related_name='alertas_recebidos',
        verbose_name='Morador'
    )
    canal = models.CharField(max_length=30, choices=CANAIS, default='aplicativo', verbose_name='Canal de Entrega')
    status = models.CharField(max_length=20, choices=STATUS, default='pendente', verbose_name='Status da Entrega')
    tentativas = models.PositiveIntegerField(default=0, verbose_name='Tentativas de Envio')
    data_hora_envio = models.DateTimeField(auto_now_add=True, verbose_name='Data e Hora de Envio')
    data_hora_entrega = models.DateTimeField(null=True, blank=True, verbose_name='Data e Hora de Entrega')
    mensagem_erro = models.TextField(null=True, blank=True, verbose_name='Mensagem de Erro')

    class Meta:
        db_table = 'entrega_alerta'
        verbose_name = 'Entrega de Alerta'
        verbose_name_plural = 'Entregas de Alertas'
        ordering = ['-data_hora_envio']

    def __str__(self):
        return f"Entrega do Alerta #{self.alerta_id} para {self.morador.nome_completo} ({self.status})"
