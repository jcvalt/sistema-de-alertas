"""
Comando de Gerenciamento do Django para Carga de Dados de Demonstração
Uso: python manage.py popular_dados_demonstracao
Carrega os dados exatamente conforme o protótipo HTML e documento de requisitos.
"""
from django.core.management.base import BaseCommand
from django.db import transaction
from aplicacoes.usuarios.modelos import Usuario
from aplicacoes.areas_risco.modelos import AreaRisco
from aplicacoes.moradores.modelos import Morador
from aplicacoes.ocorrencias.modelos import Ocorrencia
from aplicacoes.acoes.modelos import AcaoPublica
from aplicacoes.prevencao.modelos import OrientacaoPrevencao
from aplicacoes.sensores.modelos import SensorMonitoramento


class Command(BaseCommand):
    help = 'Popula o banco de dados com dados de demonstração extraídos do protótipo e requisitos'

    @transaction.atomic
    def handle(self, *args, **options):
        self.stdout.write("Iniciando carga de dados de demonstração...")

        # 1. Usuários
        admin, _ = Usuario.objects.get_or_create(
            cpf="000.000.000-00",
            defaults={
                'nome_completo': 'Administrador do Sistema',
                'email': 'admin@alerta.al.gov.br',
                'celular': '(82) 98888-0001',
                'perfil': 'administrador',
                'situacao': 'ativo'
            }
        )
        admin.definir_senha("Senha@123")
        admin.save()

        defesa_civil, _ = Usuario.objects.get_or_create(
            cpf="111.111.111-11",
            defaults={
                'nome_completo': 'Defesa Civil de Maceió',
                'email': 'defesacivil@maceio.al.gov.br',
                'celular': '(82) 98888-0002',
                'perfil': 'orgao_responsavel',
                'orgao_instituicao': 'Defesa Civil de Maceió',
                'situacao': 'ativo',
                'segundo_fator_ativo': True,
                'segundo_fator_segredo': 'JBSWY3DPEHPK3PXP'
            }
        )
        defesa_civil.definir_senha("Senha@123")
        defesa_civil.save()

        usuario_maria, _ = Usuario.objects.get_or_create(
            cpf="123.456.789-00",
            defaults={
                'nome_completo': 'Maria da Silva',
                'email': 'maria.silva@email.com',
                'celular': '(82) 99999-0000',
                'perfil': 'morador',
                'situacao': 'ativo'
            }
        )
        usuario_maria.definir_senha("Senha@123")
        usuario_maria.save()

        usuario_jose, _ = Usuario.objects.get_or_create(
            cpf="222.333.444-55",
            defaults={
                'nome_completo': 'José dos Santos',
                'email': 'jose.santos@email.com',
                'celular': '(82) 99999-1111',
                'perfil': 'morador',
                'situacao': 'ativo'
            }
        )
        usuario_jose.definir_senha("Senha@123")
        usuario_jose.save()

        usuario_ana, _ = Usuario.objects.get_or_create(
            cpf="333.444.555-66",
            defaults={
                'nome_completo': 'Ana Paula Oliveira',
                'email': 'ana.oliveira@email.com',
                'celular': '(82) 99999-2222',
                'perfil': 'morador',
                'situacao': 'ativo'
            }
        )
        usuario_ana.definir_senha("Senha@123")
        usuario_ana.save()

        # 2. Áreas de Risco (Protótipo HTML)
        area_pinheiro, _ = AreaRisco.objects.get_or_create(
            nome="Encosta do Pinheiro",
            defaults={
                'bairro': 'Pinheiro',
                'municipio': 'Maceió',
                'delimitacao_geografica': 'Setor Encosta Alta - Polígono Maceió',
                'tipo_risco': 'Deslizamento',
                'nivel_risco_atual': 'Alto',
                'situacao': 'Ativa'
            }
        )

        area_mutange, _ = AreaRisco.objects.get_or_create(
            nome="Grotão do Mutange",
            defaults={
                'bairro': 'Mutange',
                'municipio': 'Maceió',
                'delimitacao_geografica': 'Setor Encosta Lagoa - Mutange',
                'tipo_risco': 'Deslizamento',
                'nivel_risco_atual': 'Médio',
                'situacao': 'Em monitoramento'
            }
        )

        area_jaragua, _ = AreaRisco.objects.get_or_create(
            nome="Baixa do Jaraguá",
            defaults={
                'bairro': 'Jaraguá',
                'municipio': 'Maceió',
                'delimitacao_geografica': 'Bacia Central Baixa - Jaraguá',
                'tipo_risco': 'Alagamento',
                'nivel_risco_atual': 'Baixo',
                'situacao': 'Ativa'
            }
        )

        # 3. Moradores
        morador_maria, _ = Morador.objects.get_or_create(
            cpf=usuario_maria.cpf,
            defaults={
                'usuario': usuario_maria,
                'nome_completo': usuario_maria.nome_completo,
                'celular': usuario_maria.celular,
                'cep': '57057-000',
                'logradouro': 'Rua das Acácias',
                'numero': '120',
                'bairro': 'Pinheiro',
                'municipio': 'Maceió',
                'estado': 'AL',
                'area_risco': area_pinheiro,
                'quantidade_pessoas_residencia': 4,
                'possui_cadeirante': True,
                'quantidade_cadeirantes': 1,
                'possui_necessidade_especial': False
            }
        )

        morador_jose, _ = Morador.objects.get_or_create(
            cpf=usuario_jose.cpf,
            defaults={
                'usuario': usuario_jose,
                'nome_completo': usuario_jose.nome_completo,
                'celular': usuario_jose.celular,
                'cep': '57057-010',
                'logradouro': 'Beco da Paz',
                'numero': '15',
                'bairro': 'Pinheiro',
                'municipio': 'Maceió',
                'estado': 'AL',
                'area_risco': area_pinheiro,
                'quantidade_pessoas_residencia': 2,
                'possui_cadeirante': False,
                'quantidade_cadeirantes': 0,
                'possui_necessidade_especial': True
            }
        )
        morador_jose.descricao_necessidade_especial = "Hipertensão"
        morador_jose.save()

        morador_ana, _ = Morador.objects.get_or_create(
            cpf=usuario_ana.cpf,
            defaults={
                'usuario': usuario_ana,
                'nome_completo': usuario_ana.nome_completo,
                'celular': usuario_ana.celular,
                'cep': '57017-020',
                'logradouro': 'Rua do Sol',
                'numero': '48',
                'bairro': 'Mutange',
                'municipio': 'Maceió',
                'estado': 'AL',
                'area_risco': area_mutange,
                'quantidade_pessoas_residencia': 3,
                'possui_cadeirante': False,
                'quantidade_cadeirantes': 0,
                'possui_necessidade_especial': False
            }
        )

        # 4. Ocorrências (Protótipo HTML)
        Ocorrencia.objects.get_or_create(
            morador=morador_maria,
            tipo="Rachadura em casa",
            defaults={
                'localizacao': 'Rua das Acácias, 120',
                'descricao': 'Fissuras diagonais na parede da sala aumentando após a chuva de ontem.',
                'situacao': 'Em análise'
            }
        )

        # 5. Ações Públicas (Protótipo HTML)
        AcaoPublica.objects.get_or_create(
            titulo="Obra de contenção de barreira",
            defaults={
                'texto': 'Instalação de muro de arrimo e drenagem. Previsão: 45 dias.',
                'area_risco': area_pinheiro,
                'tipo': 'Ação em andamento',
                'publicado_por': defesa_civil
            }
        )
        AcaoPublica.objects.get_or_create(
            titulo="Limpeza de canais",
            defaults={
                'texto': 'Canais desobstruídos antes do período de chuvas.',
                'area_risco': area_jaragua,
                'tipo': 'Concluída',
                'publicado_por': defesa_civil
            }
        )
        AcaoPublica.objects.get_or_create(
            titulo="Comunicado",
            defaults={
                'texto': 'Simulado de evacuação no dia 15/11, às 9h.',
                'area_risco': None,
                'tipo': 'Comunicado',
                'publicado_por': defesa_civil
            }
        )

        # 6. Prevenção (Protótipo HTML)
        OrientacaoPrevencao.objects.get_or_create(
            categoria="Antes: prepare-se",
            defaults={
                'titulo': 'Antes: prepare-se',
                'conteudo': 'Separe documentos, lanterna, água e remédios em uma mochila. Combine com a família um ponto de encontro seguro.',
                'ordem_exibicao': 1,
                'publicado_por': defesa_civil
            }
        )
        OrientacaoPrevencao.objects.get_or_create(
            categoria="Durante: o que fazer",
            defaults={
                'titulo': 'Durante: o que fazer',
                'conteudo': 'Saia da casa se receber alerta de nível Emergência. Não volte para buscar objetos. Siga as orientações da Defesa Civil.',
                'ordem_exibicao': 2,
                'publicado_por': defesa_civil
            }
        )
        OrientacaoPrevencao.objects.get_or_create(
            categoria="Depois: retorno",
            defaults={
                'titulo': 'Depois: retorno',
                'conteudo': 'Só volte quando o órgão liberar. Observe rachaduras novas e notifique pelo app.',
                'ordem_exibicao': 3,
                'publicado_por': defesa_civil
            }
        )

        # 7. Sensores (RF007)
        SensorMonitoramento.objects.get_or_create(
            identificacao="SNS-PIN-01",
            defaults={
                'tipo_sensor': 'Pluviômetro e inclinômetro de encosta',
                'area_risco': area_pinheiro,
                'limite_referencia_maximo': 45.00,
                'unidade_medida': 'mm/h',
                'situacao': 'Ativo'
            }
        )

        self.stdout.write(self.style.SUCCESS("Dados de demonstração carregados com sucesso!"))
