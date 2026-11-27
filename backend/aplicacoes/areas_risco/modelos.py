"""
Modelos do Módulo de Cadastro de Áreas de Risco (RF002, Tópico 1.1 da Ata)
Regras:
- Somente o órgão responsável pode criar, alterar ou desativar áreas.
- Áreas NUNCA são excluídas: usam o campo 'situacao', preservando o histórico.
- Domínios:
    tipo_risco: Deslizamento, Alagamento
    nivel_risco_atual: Baixo, Médio, Alto
    situacao: Ativa, Em monitoramento, Desativada
"""
from django.db import models


class AreaRisco(models.Model):
    TIPOS_RISCO = [
        ('Deslizamento', 'Deslizamento'),
        ('Alagamento', 'Alagamento'),
    ]

    NIVEIS_RISCO = [
        ('Baixo', 'Baixo'),
        ('Médio', 'Médio'),
        ('Alto', 'Alto'),
    ]

    SITUACOES = [
        ('Ativa', 'Ativa'),
        ('Em monitoramento', 'Em monitoramento'),
        ('Desativada', 'Desativada'),
    ]

    nome = models.CharField(max_length=255, unique=True, verbose_name='Nome da Área')
    bairro = models.CharField(max_length=150, verbose_name='Bairro')
    municipio = models.CharField(max_length=150, verbose_name='Município')
    delimitacao_geografica = models.TextField(verbose_name='Localização / Delimitação Geográfica')
    tipo_risco = models.CharField(max_length=50, choices=TIPOS_RISCO, verbose_name='Tipo de Risco')
    nivel_risco_atual = models.CharField(max_length=20, choices=NIVEIS_RISCO, verbose_name='Nível de Risco Atual')
    situacao = models.CharField(
        max_length=30,
        choices=SITUACOES,
        default='Ativa',
        verbose_name='Situação da Área'
    )
    criado_em = models.DateTimeField(auto_now_add=True, verbose_name='Criado em')
    atualizado_em = models.DateTimeField(auto_now=True, verbose_name='Atualizado em')

    class Meta:
        db_table = 'area_risco'
        verbose_name = 'Área de Risco'
        verbose_name_plural = 'Áreas de Risco'
        ordering = ['nome']

    def __str__(self):
        return f"{self.nome} ({self.bairro} - {self.municipio})"
