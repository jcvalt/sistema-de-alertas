"""
Módulo de Tratamento de Erros e Exceções (RNF01)
Padroniza todas as respostas de erro da API com mensagens em português compreensíveis ao cidadão.
"""
from rest_framework.views import exception_handler
from rest_framework.response import Response
from rest_framework import status


def tratador_excecoes_personalizado(exc, context):
    """
    Tratador global de exceções para garantir mensagens de erro claras e amigáveis (RNF01).
    """
    resposta = exception_handler(exc, context)

    if resposta is not None:
        dados_originais = resposta.data
        mensagem_geral = "Não foi possível concluir a solicitação."

        # Se houver detalhe específico ou mensagem de erro
        if isinstance(dados_originais, dict):
            if 'detail' in dados_originais:
                mensagem_geral = str(dados_originais['detail'])
            else:
                primeiro_campo = next(iter(dados_originais))
                primeiro_erro = dados_originais[primeiro_campo]
                if isinstance(primeiro_erro, list) and len(primeiro_erro) > 0:
                    mensagem_geral = f"{primeiro_campo}: {primeiro_erro[0]}"
                else:
                    mensagem_geral = f"{primeiro_campo}: {primeiro_erro}"
        elif isinstance(dados_originais, list) and len(dados_originais) > 0:
            mensagem_geral = str(dados_originais[0])

        resposta.data = {
            'sucesso': False,
            'mensagem': mensagem_geral,
            'detalhes': dados_originais,
            'status_codigo': resposta.status_code
        }

    return resposta
