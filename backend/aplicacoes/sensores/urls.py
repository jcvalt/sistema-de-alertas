from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .visoes import VisaoReceberLeitura, ConjuntoVisaoSensor, ConjuntoVisaoAvisoSensor

roteador = DefaultRouter()
roteador.register(r'avisos', ConjuntoVisaoAvisoSensor, basename='sensores_avisos')
roteador.register(r'', ConjuntoVisaoSensor, basename='sensores')

urlpatterns = [
    path('leituras/', VisaoReceberLeitura.as_view(), name='sensores_leituras'),
    path('', include(roteador.urls)),
]
