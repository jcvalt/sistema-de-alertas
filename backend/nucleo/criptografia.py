"""
Módulo de Criptografia de Dados Sensíveis (RS002 / RNF06 - LGPD)
Responsável por criptografar e descriptografar dados sensíveis de saúde e mobilidade em repouso.
"""
import base64
import hashlib
from django.conf import settings
from cryptography.fernet import Fernet


class ServicoCriptografia:
    """
    Serviço POO para operações criptográficas simétricas (Fernet/AES-128-CBC + HMAC-SHA256).
    Garante proteção em repouso para dados de saúde e mobilidade (RS002).
    """

    def __init__(self):
        chave_config = getattr(settings, 'CHAVE_CRIPTOGRAFIA_DADOS_SENSIVEIS', 'chave-padrao-desenvolvimento')
        # Deriva uma chave de 32 bytes em base64 válida para o Fernet
        hash_chave = hashlib.sha256(chave_config.encode('utf-8')).digest()
        chave_fernet = base64.urlsafe_b64encode(hash_chave)
        self._cifrador = Fernet(chave_fernet)

    def criptografar(self, texto_plano: str) -> str:
        """Criptografa um texto em claro e retorna uma string segura."""
        if not texto_plano:
            return ""
        dados_bytes = texto_plano.encode('utf-8')
        cifrado = self._cifrador.encrypt(dados_bytes)
        return cifrado.decode('utf-8')

    def descriptografar(self, texto_cifrado: str) -> str:
        """Descriptografa uma string cifrada retornando o texto original."""
        if not texto_cifrado:
            return ""
        try:
            dados_bytes = texto_cifrado.encode('utf-8')
            plano = self._cifrador.decrypt(dados_bytes)
            return plano.decode('utf-8')
        except Exception:
            # Em caso de falha ou dado legado em texto puro, retorna string segura
            return texto_cifrado


# Instância singleton para uso nas camadas de serviço e modelo
servico_criptografia = ServicoCriptografia()
