"""
Serviços de Negócio de Emissão e Gestão de Alertas (RF003, RS001, RS006, RNF03, Tópico 1.2 da Ata)
Regras de negócio:
- Somente o perfil de órgão responsável emite alerta (RS001, Tópico 1.2 da Ata).
- O número de moradores entregues é REAL, calculado a partir dos cadastros na área afetada (RF003).
- Fila de envio monitorada com reenvio em caso de falha (RS006).
- Registro compulsório de autor, data e hora (RS001, RNF07).
"""
from django.utils import timezone
from rest_framework.exceptions import ValidationError, PermissionDenied
from nucleo.canais_alerta import GerenciadorFilaEntrega
from nucleo.auditoria import ServicoAuditoria
from aplicacoes.moradores.modelos import Morador
from aplicacoes.areas_risco.modelos import AreaRisco
from .modelos import Alerta
from .repositorios import RepositorioAlerta


class ServicoAlerta:
    def __init__(self, repositorio: RepositorioAlerta = None):
        self._repositorio = repositorio or RepositorioAlerta()
        self._gerenciador_fila = GerenciadorFilaEntrega()

    def emitir_alerta(self, dados: dict, autor) -> dict:
        # RS001 / Tópico 1.2 da Ata: Somente o órgão responsável emite alerta
        if not autor or autor.perfil != 'orgao_responsavel':
            raise PermissionDenied("Apenas usuários com perfil de órgão responsável podem emitir alertas.")

        area_id = dados.get('area_risco')
        area = AreaRisco.objects.filter(id=area_id).first() if isinstance(area_id, int) else area_id
        if not area or area.situacao == 'Desativada':
            raise ValidationError("A área de risco informada não existe ou está desativada.")

        # Busca quantidade REAL de moradores cadastrados na área afetada (RF003)
        moradores_destinatarios = list(Morador.objects.filter(area_risco=area))
        total_moradores_reais = len(moradores_destinatarios)

        # Encerra qualquer alerta ativo anterior da mesma área para evitar sobreposição
        Alerta.objects.filter(area_risco=area, situacao='Ativo').update(
            situacao='Encerrado',
            data_hora_encerramento=timezone.now()
        )

        alerta = Alerta.objects.create(
            nivel=dados.get('nivel'),
            gravidade=dados.get('gravidade'),
            area_risco=area,
            localizacao_especifica=dados.get('localizacao_especifica', area.nome),
            descricao_orientacoes=dados.get('descricao_orientacoes'),
            autor=autor,
            situacao='Ativo',
            total_moradores_notificados=total_moradores_reais
        )

        # Despacha as entregas através da fila de canais (RS006, RNF03)
        total_entregues = self._gerenciador_fila.processar_alerta(alerta, moradores_destinatarios)

        # Log de auditoria permanente (RS001, RNF07)
        ServicoAuditoria.registrar_operacao(
            usuario=autor,
            tipo_operacao='EMISSAO_ALERTA',
            detalhes=f"Alerta nível {alerta.nivel} (Gravidade {alerta.gravidade}) emitido para {area.nome}. Entregue a {total_entregues} moradores reais.",
            area_risco=area
        )

        return {
            'alerta': alerta,
            'total_entregues_real': total_entregues,
            'mensagem_sucesso': f"Entregue a {total_entregues} moradores cadastrados em {area.nome}. Registro: autor, data e hora."
        }

    def encerrar_alerta(self, alerta_id: int, autor) -> Alerta:
        """Encerra um alerta ativo (RF003)."""
        if not autor or autor.perfil != 'orgao_responsavel':
            raise PermissionDenied("Apenas o órgão responsável pode encerrar alertas ativos.")

        alerta = self._repositorio.obter_por_id(alerta_id)
        if not alerta:
            raise ValidationError("Alerta não encontrado.")

        alerta.situacao = 'Encerrado'
        alerta.data_hora_encerramento = timezone.now()
        alerta = self._repositorio.salvar(alerta)

        ServicoAuditoria.registrar_operacao(
            usuario=autor,
            tipo_operacao='ENCERRAMENTO_ALERTA',
            detalhes=f"Alerta #{alerta.id} na área {alerta.area_risco.nome} encerrado.",
            area_risco=alerta.area_risco
        )
        return alerta

    def obter_alerta_ativo_para_morador(self, usuario) -> dict:
        """
        Consulta o alerta ativo para a área de risco onde o morador reside (RF003 / RNF05).
        """
        morador = Morador.objects.filter(usuario=usuario).first()
        if not morador:
            return {'possui_alerta': False, 'alerta': None}

        alerta_ativo = Alerta.objects.filter(
            area_risco=morador.area_risco,
            situacao='Ativo'
        ).first()

        if alerta_ativo:
            return {
                'possui_alerta': True,
                'alerta': alerta_ativo,
                'morador_area': morador.area_risco.nome
            }

        return {
            'possui_alerta': False,
            'alerta': None,
            'morador_area': morador.area_risco.nome
        }
