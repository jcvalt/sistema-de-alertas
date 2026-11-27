"""
Visões e ViewSets do Módulo de Ações e Notícias (RF005)
"""
from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticated

from nucleo.permissoes import PermissaoOrgaoEdicaoMoradorLeitura
from .modelos import AcaoPublica
from .serializadores import SerializadorAcaoPublica
from .servicos import ServicoAcaoPublica


class ConjuntoVisaoAcaoPublica(ModelViewSet):
    """
    CRUD de Ações e Notícias do Órgão Público (RF005).
    Leitura liberada a todos os autenticados; criação/edição/exclusão restrita ao órgão responsável.
    """
    queryset = AcaoPublica.objects.select_related('area_risco', 'publicado_por').all().order_by('-data_publicacao')
    serializer_class = SerializadorAcaoPublica
    permission_classes = [PermissaoOrgaoEdicaoMoradorLeitura]

    def perform_create(self, serializer):
        servico = ServicoAcaoPublica()
        acao = servico.publicar_acao(serializer.validated_data, autor=self.request.user)
        serializer.instance = acao

    def perform_destroy(self, instance):
        servico = ServicoAcaoPublica()
        servico.excluir_acao(instance.id, autor=self.request.user)
