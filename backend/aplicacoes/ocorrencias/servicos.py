"""
Serviços de Negócio de Notificação de Ocorrências (RF004, RS004, Tópico 1.2 da Ata)
Regras:
- Usuário deve estar identificado (RS004).
- Situação inicial sempre 'Recebida'.
- Somente o órgão responsável altera a situação para Em análise, Encaminhada, Resolvida ou Improcedente (RS004).
"""
from rest_framework.exceptions import ValidationError, PermissionDenied
from nucleo.auditoria import ServicoAuditoria
from aplicacoes.moradores.modelos import Morador
from .modelos import Ocorrencia
from .repositorios import RepositorioOcorrencia


class ServicoOcorrencia:
    def __init__(self, repositorio: RepositorioOcorrencia = None):
        self._repositorio = repositorio or RepositorioOcorrencia()

    def notificar_ocorrencia(self, dados: dict, usuario) -> Ocorrencia:
        morador = Morador.objects.filter(usuario=usuario).first()
        if not morador:
            raise ValidationError("Apenas moradores com cadastro ativo podem notificar ocorrências.")

        ocorrencia = Ocorrencia(
            morador=morador,
            tipo=dados.get('tipo'),
            localizacao=dados.get('localizacao'),
            descricao=dados.get('descricao'),
            foto=dados.get('foto'),
            situacao='Recebida'
        )
        return self._repositorio.salvar(ocorrencia)

    def atualizar_situacao(self, ocorrencia_id: int, nova_situacao: str, parecer: str, autor) -> Ocorrencia:
        if not autor or autor.perfil != 'orgao_responsavel':
            raise PermissionDenied("Apenas o órgão responsável pode atualizar a situação de ocorrências.")

        ocorrencia = self._repositorio.obter_por_id(ocorrencia_id)
        if not ocorrencia:
            raise ValidationError("Ocorrência não encontrada.")

        ocorrencia.situacao = nova_situacao
        if parecer:
            ocorrencia.parecer_orgao = parecer
        ocorrencia.atualizado_por = autor

        ocorrencia_salva = self._repositorio.salvar(ocorrencia)

        ServicoAuditoria.registrar_operacao(
            usuario=autor,
            tipo_operacao='ATUALIZACAO_SITUACAO_OCORRENCIA',
            detalhes=f"Ocorrência #{ocorrencia.id} alterada para '{nova_situacao}'. Parecer: {parecer or 'Nenhum'}",
            area_risco=ocorrencia.morador.area_risco
        )

        return ocorrencia_salva
