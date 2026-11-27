"""
Modelos do Módulo de Notificação de Ocorrências pelo Usuário (RF004, RS004, Tópico 1.2 da Ata)
Regras de negócio:
- A notificação NÃO é um alerta: vai ao órgão responsável, que decide se emite alerta (Tópico 1.2 da Ata).
- O morador acompanha a situação de suas notificações.
- Situações: Recebida, Em análise, Encaminhada, Resolvida, Improcedente (RS004).
- Limitação de frequência / rate limiting (RS004).
"""
from django.db import models


class Ocorrencia(models.Model):
    TIPOS = [
        ('Rachadura em casa', 'Rachadura em casa'),
        ('Solo cedendo', 'Solo cedendo'),
        ('Muro ou barreira danificado', 'Muro ou barreira danificado'),
        ('Água barrenta em nascente', 'Água barrenta em nascente'),
        ('Outro', 'Outro'),
    ]

    SITUACOES = [
        ('Recebida', 'Recebida'),
        ('Em análise', 'Em análise'),
        ('Encaminhada', 'Encaminhada'),
        ('Resolvida', 'Resolvida'),
        ('Improcedente', 'Improcedente'),
    ]

    morador = models.ForeignKey(
        'moradores.Morador',
        on_delete=models.RESTRICT,
        related_name='ocorrencias_notificadas',
        verbose_name='Morador Informante'
    )
    tipo = models.CharField(max_length=100, choices=TIPOS, verbose_name='Tipo da Ocorrência')
    localizacao = models.CharField(max_length=255, verbose_name='Localização (Endereço ou Ponto no Mapa)')
    descricao = models.TextField(verbose_name='Descrição do que foi observado')
    foto = models.FileField(
        upload_to='fotos_ocorrencias/',
        null=True,
        blank=True,
        verbose_name='Foto Anexada (Opcional)'
    )
    data_hora_registro = models.DateTimeField(auto_now_add=True, verbose_name='Data e Hora do Registro')
    situacao = models.CharField(
        max_length=30,
        choices=SITUACOES,
        default='Recebida',
        verbose_name='Situação da Ocorrência'
    )
    parecer_orgao = models.TextField(
        null=True,
        blank=True,
        verbose_name='Parecer Técnico do Órgão Responsável'
    )
    atualizado_por = models.ForeignKey(
        'usuarios.Usuario',
        on_delete=models.RESTRICT,
        null=True,
        blank=True,
        related_name='ocorrencias_analisadas',
        verbose_name='Atualizado por'
    )
    atualizado_em = models.DateTimeField(auto_now=True, verbose_name='Data da Última Atualização')

    class Meta:
        db_table = 'ocorrencia'
        verbose_name = 'Ocorrência'
        verbose_name_plural = 'Ocorrências'
        ordering = ['-data_hora_registro']

    def __str__(self):
        return f"{self.tipo} em {self.localizacao} ({self.situacao})"
