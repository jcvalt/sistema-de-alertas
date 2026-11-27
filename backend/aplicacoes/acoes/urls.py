from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .visoes import ConjuntoVisaoAcaoPublica

roteador = DefaultRouter()
roteador.register(r'', ConjuntoVisaoAcaoPublica, basename='acoes')

urlpatterns = [
    path('', include(roteador.urls)),
]
