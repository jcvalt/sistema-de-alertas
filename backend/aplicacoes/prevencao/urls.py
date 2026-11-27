from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .visoes import ConjuntoVisaoOrientacaoPrevencao

roteador = DefaultRouter()
roteador.register(r'', ConjuntoVisaoOrientacaoPrevencao, basename='prevencao')

urlpatterns = [
    path('', include(roteador.urls)),
]
