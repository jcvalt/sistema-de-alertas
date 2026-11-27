"""
Repositório de Acesso a Dados de Ocorrências (RF004)
"""
from typing import Optional, List
from .modelos import Ocorrencia


class RepositorioOcorrencia:
    def obter_por_id(self, ocorrencia_id: int) -> Optional[Ocorrencia]:
        return Ocorrencia.objects.select_related('morador', 'atualizado_por').filter(id=ocorrencia_id).first()

    def listar_por_morador(self, morador_id: int) -> List[Ocorrencia]:
        return list(
            Ocorrencia.objects.filter(morador_id=morador_id).order_by('-data_hora_registro')
        )

    def listar_todas(self) -> List[Ocorrencia]:
        return list(
            Ocorrencia.objects.select_related('morador', 'morador__area_risco').all().order_by('-data_hora_registro')
        )

    def salvar(self, ocorrencia: Ocorrencia) -> Ocorrencia:
        ocorrencia.save()
        return ocorrencia
