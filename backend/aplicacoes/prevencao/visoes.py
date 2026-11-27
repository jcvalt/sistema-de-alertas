"""
Visões e ViewSets do Módulo de Orientações de Prevenção (RF006)
"""
from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import AllowAny, IsAuthenticated

from nucleo.permissoes import PermissaoOrgaoEdicaoMoradorLeitura
from .modelos import OrientacaoPrevencao
from .serializadores import SerializadorOrientacaoPrevencao
from .servicos import ServicoOrientacaoPrevencao


class ConjuntoVisaoOrientacaoPrevencao(ModelViewSet):
    """
    CRUD de Orientações de Prevenção e Preparação (RF006).
    Consulta aberta a todos (inclusive sem autenticação/pré-condição);
    Edição/publicação restrita ao órgão responsável.
    """
    queryset = OrientacaoPrevencao.objects.select_related('area_risco', 'publicado_por').all().order_by('ordem_exibicao', 'id')
    serializer_class = SerializadorOrientacaoPrevencao

    def get_permissions(self):
        if self.action in ['list', 'retrieve']:
            return [AllowAny()]
        return [PermissaoOrgaoEdicaoMoradorLeitura()]

    def perform_create(self, serializer):
        servico = ServicoOrientacaoPrevencao()
        orientacao = servico.cadastrar_orientacao(serializer.validated_data, autor=self.request.user)
        serializer.instance = orientacao

    def perform_destroy(self, instance):
        servico = ServicoOrientacaoPrevencao()
        servico.excluir_orientacao(instance.id, autor=self.request.user)
