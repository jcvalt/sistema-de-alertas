"""
Módulo de Auditoria e Rastreabilidade (RS003, RF009, RNF07)
Registra todas as operações sensíveis, consultas emergenciais a dados de moradores e emissões de alertas.
"""
from django.db import models


class RegistroAuditoria(models.Model):
    """
    Entidade de log de auditoria permanente (RS003, RF009).
    Registra compulsóriamente quem consultou, quando e quais áreas ou filtros foram acessados.
    """
    usuario = models.ForeignKey(
        'usuarios.Usuario',
        on_delete=models.RESTRICT,
        related_name='logs_auditoria',
        verbose_name='Usuário Responsável'
    )
    tipo_operacao = models.CharField(
        max_length=100,
        verbose_name='Tipo de Operação'
    )
    area_risco = models.ForeignKey(
        'areas_risco.AreaRisco',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='logs_auditoria',
        verbose_name='Área de Risco'
    )
    detalhes = models.TextField(
        verbose_name='Detalhes da Operação'
    )
    ip_origem = models.CharField(
        max_length=50,
        null=True,
        blank=True,
        verbose_name='IP de Origem'
    )
    data_hora = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Data e Hora'
    )

    class Meta:
        db_table = 'registro_auditoria'
        verbose_name = 'Registro de Auditoria'
        verbose_name_plural = 'Registros de Auditoria'
        ordering = ['-data_hora']

    def __str__(self):
        return f"[{self.data_hora.strftime('%d/%m/%Y %H:%M')}] {self.usuario.nome_completo} - {self.tipo_operacao}"


class ServicoAuditoria:
    """Serviço POO para gravação de logs de auditoria e conformidade LGPD."""

    @staticmethod
    def registrar_acesso_emergencial(usuario, area_risco_id, filtros_aplicados: dict, ip_origem: str = None):
        """
        Registra especificamente a consulta de moradores por área em emergência (RF009 / RS003).
        """
        from aplicacoes.areas_risco.modelos import AreaRisco
        area_obj = None
        if area_risco_id and str(area_risco_id) != '-1':
            area_obj = AreaRisco.objects.filter(id=area_risco_id).first()

        RegistroAuditoria.objects.create(
            usuario=usuario,
            tipo_operacao='CONSULTA_MORADORES_EMERGENCIA',
            area_risco=area_obj,
            detalhes=f"Consulta de moradores executada com filtros: {filtros_aplicados}",
            ip_origem=ip_origem
        )

    @staticmethod
    def registrar_operacao(usuario, tipo_operacao: str, detalhes: str, area_risco=None, ip_origem: str = None):
        """Registra qualquer operação administrativa ou de emergência no sistema."""
        RegistroAuditoria.objects.create(
            usuario=usuario,
            tipo_operacao=tipo_operacao,
            area_risco=area_risco,
            detalhes=detalhes,
            ip_origem=ip_origem
        )
