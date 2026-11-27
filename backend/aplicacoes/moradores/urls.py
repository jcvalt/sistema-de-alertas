from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .visoes import VisaoMeuCadastroMorador, VisaoConsultaEmergenciaMoradores, ConjuntoVisaoMorador

roteador = DefaultRouter()
roteador.register(r'', ConjuntoVisaoMorador, basename='moradores')

urlpatterns = [
    path('me/', VisaoMeuCadastroMorador.as_view(), name='morador_meu_cadastro'),
    path('consulta-emergencia/', VisaoConsultaEmergenciaMoradores.as_view(), name='moradores_consulta_emergencia'),
    path('', include(roteador.urls)),
]
