"""
Modelos do Módulo de Divulgação de Ações e Notícias do Órgão Público (RF005)
Regras de negócio:
- Somente o órgão responsável publica; moradores apenas consultam.
- Tipos: Ação em andamento, Concluída, Comunicado.
- Área de risco relacionada é opcional (pode ser geral / todas as áreas).
"""
from django.db import models


class AcaoPublica(models.Model):
    TIPOS = [
        ('Ação em andamento', 'Ação em andamento'),
        ('Concluída', 'Concluída'),
        ('Comunicado', 'Comunicado'),
    ]

    titulo = models.CharField(max_length=255, verbose_name='Título da Ação ou Notícia')
    texto = models.TextField(verbose_name='Texto Informativo')
    data_publicacao = models.DateTimeField(auto_now_add=True, verbose_name='Data de Publicação')
    area_risco = models.ForeignKey(
        'areas_risco.AreaRisco',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='acoes_publicas',
        verbose_name='Área de Risco Relacionada (Opcional)'
    )
    tipo = models.CharField(
        max_length=50,
        choices=TIPOS,
        default='Ação em andamento',
        verbose_name='Tipo de Publicação'
    )
    publicado_por = models.ForeignKey(
        'usuarios.Usuario',
        on_delete=models.RESTRICT,
        related_name='acoes_publicadas',
        verbose_name='Publicado por'
    )

    class Meta:
        db_table = 'acao_publica'
        verbose_name = 'Ação do Órgão Público'
        verbose_name_plural = 'Ações do Órgão Público'
        ordering = ['-data_publicacao']

    def __str__(self):
        area_str = self.area_risco.nome if self.area_risco else "Todas as áreas"
        return f"[{self.tipo}] {self.titulo} - {area_str}"
