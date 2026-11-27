"""
Modelos do Módulo de Orientações de Prevenção e Preparação (RF006)
Regras de negócio:
- Conteúdo de prevenção para desastres estruturado em: Antes, Durante e Depois.
- Consulta aberta (sem pré-condição); publicação restrita ao órgão responsável.
"""
from django.db import models


class OrientacaoPrevencao(models.Model):
    CATEGORIAS = [
        ('Antes: prepare-se', 'Antes: prepare-se'),
        ('Durante: o que fazer', 'Durante: o que fazer'),
        ('Depois: retorno', 'Depois: retorno'),
    ]

    titulo = models.CharField(max_length=255, verbose_name='Título da Orientação')
    conteudo = models.TextField(verbose_name='Conteúdo das Orientações')
    categoria = models.CharField(max_length=50, choices=CATEGORIAS, verbose_name='Categoria')
    area_risco = models.ForeignKey(
        'areas_risco.AreaRisco',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='orientacoes_prevencao',
        verbose_name='Área de Risco Relacionada (Opcional)'
    )
    ordem_exibicao = models.PositiveIntegerField(default=0, verbose_name='Ordem de Exibição')
    publicado_por = models.ForeignKey(
        'usuarios.Usuario',
        on_delete=models.RESTRICT,
        related_name='orientacoes_publicadas',
        verbose_name='Publicado por'
    )
    criado_em = models.DateTimeField(auto_now_add=True, verbose_name='Criado em')

    class Meta:
        db_table = 'orientacao_prevencao'
        verbose_name = 'Orientação de Prevenção'
        verbose_name_plural = 'Orientações de Prevenção'
        ordering = ['ordem_exibicao', 'id']

    def __str__(self):
        return f"[{self.categoria}] {self.titulo}"
