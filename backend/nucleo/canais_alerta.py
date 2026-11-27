"""
Módulo de Canais de Entrega de Alertas (RS006, RNF03)
Implementa arquitetura orientada a objetos (SOLID) com canais de envio intercambiáveis.
"""
from abc import ABC, abstractmethod
from datetime import datetime, timezone
from django.utils import timezone as django_timezone


class CanalEntregaBase(ABC):
    """Classe base abstrata para canais de notificação e entrega de alertas."""

    @property
    @abstractmethod
    def nome_canal(self) -> str:
        """Identificador textual do canal (ex: aplicativo, sms, whatsapp)."""
        pass

    @abstractmethod
    def enviar(self, morador, alerta) -> bool:
        """
        Executa o envio do alerta para o morador especificado.
        Retorna True em caso de sucesso ou False em caso de falha.
        """
        pass


class CanalAplicativo(CanalEntregaBase):
    """
    Canal de notificação interno do aplicativo (RNF04 / RS006).
    Disponibiliza o alerta no feed imediato e push/polling curto do app.
    """

    @property
    def nome_canal(self) -> str:
        return 'aplicativo'

    def enviar(self, morador, alerta) -> bool:
        # No canal do aplicativo, a entrega é consolidada com sucesso no registro
        # ficando disponível para a consulta imediata do app do morador (< 60s - RNF03)
        return True


class CanalSMS(CanalEntregaBase):
    """Adaptador para integração futura de envio de SMS (extensibilidade RS006)."""

    @property
    def nome_canal(self) -> str:
        return 'sms'

    def enviar(self, morador, alerta) -> bool:
        # Interface extensível pronta para receber provedor de SMS
        return False


class CanalWhatsApp(CanalEntregaBase):
    """Adaptador para integração futura de envio via WhatsApp (extensibilidade RS006)."""

    @property
    def nome_canal(self) -> str:
        return 'whatsapp'

    def enviar(self, morador, alerta) -> bool:
        # Interface extensível pronta para receber provedor de mensagens instantâneas
        return False


class GerenciadorFilaEntrega:
    """
    Gerenciador POO da fila de envio e reenvio de alertas (RS006).
    Monitora a fila, dispara entregas e registra status e retentativas.
    """

    def __init__(self, canais=None):
        self._canais = canais or [CanalAplicativo()]

    def processar_alerta(self, alerta, moradores_destinatarios) -> int:
        """
        Enfileira e despacha a entrega do alerta para todos os moradores da área de risco.
        Retorna a contagem total de entregas efetuadas com sucesso.
        """
        from aplicacoes.alertas.modelos import EntregaAlerta

        total_sucesso = 0
        for morador in moradores_destinatarios:
            for canal in self._canais:
                registro_entrega, _ = EntregaAlerta.objects.get_or_create(
                    alerta=alerta,
                    morador=morador,
                    canal=canal.nome_canal,
                    defaults={'status': 'pendente', 'tentativas': 0}
                )

                sucesso = canal.enviar(morador, alerta)
                registro_entrega.tentativas += 1

                if sucesso:
                    registro_entrega.status = 'entregue'
                    registro_entrega.data_hora_entrega = django_timezone.now()
                    registro_entrega.mensagem_erro = None
                    total_sucesso += 1
                else:
                    registro_entrega.status = 'falha'
                    registro_entrega.mensagem_erro = "Falha no canal de comunicação externo."

                registro_entrega.save()

        return total_sucesso

    def reenviar_falhas(self, alerta_id: int):
        """Reexecuta envio para entregas que permaneceram com status de falha (RS006)."""
        from aplicacoes.alertas.modelos import EntregaAlerta
        falhas = EntregaAlerta.objects.filter(alerta_id=alerta_id, status='falha')
        for entrega in falhas:
            canal = next((c for c in self._canais if c.nome_canal == entrega.canal), None)
            if canal:
                entrega.tentativas += 1
                if canal.enviar(entrega.morador, entrega.alerta):
                    entrega.status = 'entregue'
                    entrega.data_hora_entrega = django_timezone.now()
                    entrega.mensagem_erro = None
                entrega.save()
