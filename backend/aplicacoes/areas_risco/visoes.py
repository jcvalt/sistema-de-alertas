"""
Visões e ViewSets do Módulo de Áreas de Risco (RF002)
"""
from rest_framework.viewsets import ModelViewSet
from rest_framework.response import Response
from rest_framework import status
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated

from nucleo.permissoes import PermissaoOrgaoOuAdministrador
from .modelos import AreaRisco
from .serializadores import SerializadorAreaRisco
from .servicos import ServicoAreaRisco


class ConjuntoVisaoAreaRisco(ModelViewSet):
    queryset = AreaRisco.objects.all().order_by('nome')
    serializer_class = SerializadorAreaRisco

    def get_permissions(self):
        # Leitura aberta para qualquer autenticado (ex: morador precisa ver para se vincular)
        if self.action in ['list', 'retrieve']:
            return [IsAuthenticated()]
        # Criação, alteração e desativação restritas ao órgão responsável e administrador (RF002)
        return [PermissaoOrgaoOuAdministrador()]

    def perform_create(self, serializer):
        servico = ServicoAreaRisco()
        area = servico.cadastrar_area(serializer.validated_data)
        serializer.instance = area

    def perform_update(self, serializer):
        servico = ServicoAreaRisco()
        area = servico.atualizar_area(serializer.instance.id, serializer.validated_data)
        serializer.instance = area

    def destroy(self, request, *args, **kwargs):
        """RF002: Áreas NUNCA são excluídas do banco de dados."""
        return Response(
            {'mensagem': 'Áreas de risco não podem ser excluídas. Utilize o botão Desativar para preservar o histórico.'},
            status=status.HTTP_400_BAD_REQUEST
        )

    @action(detail=True, methods=['post'], url_path='alternar-situacao')
    def alternar_situacao(self, request, pk=None):
        servico = ServicoAreaRisco()
        area_atualizada = servico.alternar_situacao(area_id=int(pk))
        return Response(SerializadorAreaRisco(area_atualizada).data, status=status.HTTP_200_OK)
