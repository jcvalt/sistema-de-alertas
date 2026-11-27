"""
Módulo de Limitação de Frequência / Throttling (RS004)
Evita envio em excesso ou notificações falsas que sobrecarreguem o órgão responsável.
"""
from rest_framework.throttling import UserRateThrottle


class LimitadorFrequenciaOcorrencia(UserRateThrottle):
    """
    Limita a quantidade de ocorrências enviadas por um mesmo morador a 10 por hora (RS004).
    """
    scope = 'ocorrencia_envio'
    rate = '10/hour'
