#!/usr/bin/env python
"""Utilitário de linha de comando para tarefas administrativas do Django."""
import os
import sys


def principal():
    """Executa tarefas administrativas."""
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'configuracao.settings')
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Não foi possível importar o Django. Verifique se ele está instalado e "
            "disponível na sua variável de ambiente PYTHONPATH ou no ambiente virtual."
        ) from exc
    execute_from_command_line(sys.argv)


if __name__ == '__main__':
    principal()
