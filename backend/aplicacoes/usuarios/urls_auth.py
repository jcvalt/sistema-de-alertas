from django.urls import path
from .visoes import VisaoLogin, VisaoValidarSegundoFator, VisaoCadastroUsuario, VisaoCadastroServidor

urlpatterns = [
    path('login/', VisaoLogin.as_view(), name='auth_login'),
    path('segundo-fator/', VisaoValidarSegundoFator.as_view(), name='auth_segundo_fator'),
    path('cadastro/', VisaoCadastroUsuario.as_view(), name='auth_cadastro'),
    path('cadastro-servidor/', VisaoCadastroServidor.as_view(), name='auth_cadastro_servidor'),
]
