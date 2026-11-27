"""
Repositório de Acesso a Dados de Moradores (RF001, RF009)
"""
from typing import Optional, List
from .modelos import Morador, HistoricoMorador


class RepositorioMorador:
    def obter_por_id(self, morador_id: int) -> Optional[Morador]:
        return Morador.objects.select_related('area_risco', 'usuario').filter(id=morador_id).first()

    def obter_por_usuario_id(self, usuario_id: int) -> Optional[Morador]:
        return Morador.objects.select_related('area_risco', 'usuario').filter(usuario_id=usuario_id).first()

    def obter_por_cpf(self, cpf: str) -> Optional[Morador]:
        return Morador.objects.select_related('area_risco', 'usuario').filter(cpf=cpf).first()

    def listar_por_area(self, area_risco_id: int) -> List[Morador]:
        return list(
            Morador.objects.select_related('area_risco')
            .filter(area_risco_id=area_risco_id)
            .order_by('nome_completo')
        )

    def listar_todos(self) -> List[Morador]:
        return list(Morador.objects.select_related('area_risco').all().order_by('nome_completo'))

    def salvar(self, morador: Morador) -> Morador:
        morador.save()
        return morador

    def registrar_historico(self, historico: HistoricoMorador) -> HistoricoMorador:
        historico.save()
        return historico
