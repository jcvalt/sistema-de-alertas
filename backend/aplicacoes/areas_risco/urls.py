from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .visoes import ConjuntoVisaoAreaRisco

roteador = DefaultRouter()
roteador.register(r'', ConjuntoVisaoAreaRisco, basename='areas_risco')

urlpatterns = [
    path('', include(roteador.urls)),
]
