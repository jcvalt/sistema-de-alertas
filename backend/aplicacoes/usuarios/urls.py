from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .visoes import ConjuntoVisaoUsuario

roteador = DefaultRouter()
roteador.register(r'', ConjuntoVisaoUsuario, basename='usuarios')

urlpatterns = [
    path('', include(roteador.urls)),
]
