import os
from pathlib import Path
from dotenv import load_dotenv

# Carrega variáveis do arquivo .env caso exista
load_dotenv()

BASE_DIR = Path(__file__).resolve().parent.parent

SECRET_KEY = os.getenv(
    'CHAVE_SECRETA_DJANGO',
    'padrao-inseguro-apenas-para-desenvolvimento-alerta-desastres-2026'
)

DEBUG = os.getenv('MODO_DEPURACAO', 'True').lower() in ('true', '1', 't')

ALLOWED_HOSTS = [host.strip() for host in os.getenv('HOSTS_PERMITIDOS', '*').split(',') if host.strip()]

# Aplicações instaladas
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',

    # Bibliotecas de terceiros
    'corsheaders',
    'rest_framework',

    # Módulos do Sistema de Alerta e Prevenção de Desastres
    'nucleo.apps.NucleoConfig',
    'aplicacoes.usuarios.apps.UsuariosConfig',
    'aplicacoes.areas_risco.apps.AreasRiscoConfig',
    'aplicacoes.moradores.apps.MoradoresConfig',
    'aplicacoes.alertas.apps.AlertasConfig',
    'aplicacoes.ocorrencias.apps.OcorrenciasConfig',
    'aplicacoes.acoes.apps.AcoesConfig',
    'aplicacoes.prevencao.apps.PrevencaoConfig',
    'aplicacoes.sensores.apps.SensoresConfig',
]

MIDDLEWARE = [
    'corsheaders.middleware.CorsMiddleware',
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'configuracao.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'configuracao.wsgi.application'

# Configuração do Banco de Dados
# Primário: PostgreSQL conforme especificação. Se DB_ENGINE=sqlite ou falha, fallback local para dev.
DB_ENGINE = os.getenv('DB_ENGINE', 'django.db.backends.postgresql')
if 'postgresql' in DB_ENGINE and os.getenv('DB_NAME'):
    DATABASES = {
        'default': {
            'ENGINE': 'django.db.backends.postgresql',
            'NAME': os.getenv('DB_NAME', 'alerta_desastres_db'),
            'USER': os.getenv('DB_USER', 'postgres'),
            'PASSWORD': os.getenv('DB_PASSWORD', 'postgres'),
            'HOST': os.getenv('DB_HOST', 'localhost'),
            'PORT': os.getenv('DB_PORT', '5432'),
        }
    }
else:
    DATABASES = {
        'default': {
            'ENGINE': 'django.db.backends.sqlite3',
            'NAME': BASE_DIR / 'db.sqlite3',
        }
    }

AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]

LANGUAGE_CODE = 'pt-br'
TIME_ZONE = 'America/Maceio'
USE_I18N = True
USE_TZ = True

STATIC_URL = '/static/'
STATIC_ROOT = BASE_DIR / 'arquivos_estaticos'

MEDIA_URL = '/midia/'
MEDIA_ROOT = BASE_DIR / 'arquivos_midia'

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# Configuração do Django REST Framework
REST_FRAMEWORK = {
    'DEFAULT_AUTHENTICATION_CLASSES': [
        'nucleo.autenticacao_jwt.AutenticacaoJWT',
    ],
    'DEFAULT_PERMISSION_CLASSES': [
        'rest_framework.permissions.IsAuthenticated',
    ],
    'EXCEPTION_HANDLER': 'nucleo.tratador_erros.tratador_excecoes_personalizado',
    'DEFAULT_THROTTLE_CLASSES': [
        'rest_framework.throttling.AnonRateThrottle',
        'rest_framework.throttling.UserRateThrottle',
    ],
    'DEFAULT_THROTTLE_RATES': {
        'anon': '60/minute',
        'user': '120/minute',
        'ocorrencia_envio': '10/hour',  # RS004: Throttling de ocorrencias
    }
}

# Configurações do CORS
CORS_ALLOW_ALL_ORIGINS = True
CORS_ALLOW_CREDENTIALS = True

# Chaves de Criptografia e Segurança
CHAVE_CRIPTOGRAFIA_DADOS_SENSIVEIS = os.getenv(
    'CHAVE_CRIPTOGRAFIA_DADOS_SENSIVEIS',
    'zG6_mK6eDqvK4Q9f3B7t1X5jR8nC0vL2yH4pE8uI3w0='
)
JWT_CHAVE_ASSINATURA = os.getenv('JWT_CHAVE_ASSINATURA', SECRET_KEY)
JWT_EXPIRACAO_MINUTOS = int(os.getenv('JWT_EXPIRACAO_MINUTOS', '120'))
