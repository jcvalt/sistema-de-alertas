from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from .visoes_frontend import VisaoFrontend

urlpatterns = [
    path('admin/', admin.site.urls),

    # Frontend SPA com Fidelidade Visual Idêntica ao Protótipo e Conexão às APIs
    path('', VisaoFrontend.as_view(), name='frontend_raiz'),

    # Endpoints da API REST em Português
    path('api/auth/', include('aplicacoes.usuarios.urls_auth')),
    path('api/usuarios/', include('aplicacoes.usuarios.urls')),
    path('api/areas-risco/', include('aplicacoes.areas_risco.urls')),
    path('api/moradores/', include('aplicacoes.moradores.urls')),
    path('api/alertas/', include('aplicacoes.alertas.urls')),
    path('api/ocorrencias/', include('aplicacoes.ocorrencias.urls')),
    path('api/acoes/', include('aplicacoes.acoes.urls')),
    path('api/prevencao/', include('aplicacoes.prevencao.urls')),
    path('api/sensores/', include('aplicacoes.sensores.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
