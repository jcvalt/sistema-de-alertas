from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .visoes import VisaoEmitirAlerta, VisaoEncerrarAlerta, VisaoAlertaAtivo, ConjuntoVisaoAlerta

roteador = DefaultRouter()
roteador.register(r'historico', ConjuntoVisaoAlerta, basename='alertas_historico')

urlpatterns = [
    path('emitir/', VisaoEmitirAlerta.as_view(), name='alertas_emitir'),
    path('<int:pk>/encerrar/', VisaoEncerrarAlerta.as_view(), name='alertas_encerrar'),
    path('ativo/', VisaoAlertaAtivo.as_view(), name='alertas_ativo'),
    path('', include(roteador.urls)),
]
