"""
Serviços de Negócio de Cadastro de Moradores e Socorro (RF001, RF009, RS002, RS003, RS005, RNF07)
Regras de negócio:
- Residência deve estar em área de risco cadastrada (Tópico 1.1 da Ata).
- O CPF identifica o morador e NÃO pode ser alterado após o cadastro.
- Histórico completo de alterações com autor, data, hora, campo e valores (RNF07).
- Log compulsório de auditoria ao consultar moradores para emergência (RS003 / RF009).
"""
from django.utils import timezone
from rest_framework.exceptions import ValidationError
from nucleo.auditoria import ServicoAuditoria
from .modelos import Morador, HistoricoMorador
from .repositorios import RepositorioMorador
from aplicacoes.areas_risco.modelos import AreaRisco


class ServicoMorador:
    def __init__(self, repositorio: RepositorioMorador = None):
        self._repositorio = repositorio or RepositorioMorador()

    def cadastrar_morador(self, dados: dict, autor) -> Morador:
        cpf = dados.get('cpf')
        if not cpf:
            raise ValidationError("O campo CPF é obrigatório.")

        if self._repositorio.obter_por_cpf(cpf):
            raise ValidationError(f"Já existe morador cadastrado com o CPF {cpf}.")

        area_id = dados.get('area_risco')
        area = AreaRisco.objects.filter(id=area_id).first() if isinstance(area_id, int) else area_id
        if not area or area.situacao == 'Desativada':
            raise ValidationError("A residência deve estar obrigatoriamente vinculada a uma área de risco ativa.")

        descricao_saude = dados.pop('descricao_necessidade_especial', None)

        morador = Morador(**dados)
        if descricao_saude:
            morador.descricao_necessidade_especial = descricao_saude

        morador = self._repositorio.salvar(morador)

        # Registro no histórico de criação
        HistoricoMorador.objects.create(
            morador=morador,
            autor=autor,
            campo_alterado='CADASTRO_INICIAL',
            valor_anterior=None,
            valor_novo=f"Cadastro realizado na área {area.nome}",
            justificativa="Cadastro de Morador"
        )

        return morador

    def atualizar_morador(self, morador_id: int, dados_novos: dict, autor) -> Morador:
        morador = self._repositorio.obter_por_id(morador_id)
        if not morador:
            raise ValidationError("Morador não encontrado.")

        # Regra Inegociável: CPF NÃO pode ser alterado após o cadastro (RF001)
        if 'cpf' in dados_novos and dados_novos['cpf'] != morador.cpf:
            raise ValidationError("O CPF do morador não pode ser alterado.")

        campos_rastreaveis = [
            'nome_completo',
            'celular',
            'cep',
            'logradouro',
            'numero',
            'bairro',
            'municipio',
            'complemento',
            'area_risco',
            'quantidade_pessoas_residencia',
            'relacao_pessoas_residencia',
            'possui_cadeirante',
            'quantidade_cadeirantes',
            'possui_necessidade_especial',
        ]

        # Compara e gera histórico para cada alteração (RF001 / RNF07)
        for campo in campos_rastreaveis:
            if campo in dados_novos:
                valor_antigo = getattr(morador, campo)
                valor_novo = dados_novos[campo]
                if str(valor_antigo) != str(valor_novo):
                    HistoricoMorador.objects.create(
                        morador=morador,
                        autor=autor,
                        campo_alterado=campo,
                        valor_anterior=str(valor_antigo),
                        valor_novo=str(valor_novo),
                        justificativa="Atualização de dados cadastrais pelo morador/agente"
                    )
                    setattr(morador, campo, valor_novo)

        # Atualização do campo sensível de saúde (RS002)
        if 'descricao_necessidade_especial' in dados_novos:
            desc_antiga = morador.descricao_necessidade_especial
            desc_nova = dados_novos['descricao_necessidade_especial']
            if desc_antiga != desc_nova:
                HistoricoMorador.objects.create(
                    morador=morador,
                    autor=autor,
                    campo_alterado='descricao_necessidade_especial',
                    valor_anterior='[DADO SENSÍVEL ANTERIOR]',
                    valor_novo='[DADO SENSÍVEL ATUALIZADO]',
                    justificativa="Atualização de dados sensíveis de saúde"
                )
                morador.descricao_necessidade_especial = desc_nova

        morador.data_ultima_atualizacao = timezone.now()
        return self._repositorio.salvar(morador)

    def consultar_emergencia(self, usuario, area_risco_id=None, ip_origem: str = None) -> list:
        """
        Consulta rápida de moradores de área afetada para socorro (RF009).
        Audita e registra todo acesso (RS003).
        """
        filtros = {'area_risco_id': area_risco_id} if area_risco_id and str(area_risco_id) != '-1' else {}

        # Log obrigatório de auditoria (RS003, RF009)
        ServicoAuditoria.registrar_acesso_emergencial(
            usuario=usuario,
            area_risco_id=area_risco_id,
            filtros_aplicados=filtros,
            ip_origem=ip_origem
        )

        if area_risco_id and str(area_risco_id) != '-1':
            return self._repositorio.listar_por_area(int(area_risco_id))

        return self._repositorio.listar_todos()
