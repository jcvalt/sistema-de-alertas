from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .visoes import VisaoNotificarOcorrencia, VisaoMinhasOcorrencias, ConjuntoVisaoOcorrencia

roteador = DefaultRouter()
roteador.register(r'', ConjuntoVisaoOcorrencia, basename='ocorrencias')

urlpatterns = [
    path('notificar/', VisaoNotificarOcorrencia.as_view(), name='ocorrencias_notificar'),
    path('minhas/', VisaoMinhasOcorrencias.as_view(), name='ocorrencias_minhas'),
    path('', include(roteador.urls)),
]
