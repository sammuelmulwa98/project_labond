from pathlib import Path
import os
from decouple import config

BASE_DIR = 'base_dir'

SECRET_KEY = 'secret_key'
DEBUG = 'false'

# --- ADMINS ---
ADMINS = ['']

ALLOWED_HOSTS = ['127.0.0.1', 'localhost']  # Add your domain for production

INSTALLED_APPS = [
    # Django's built-in apps

    'django_extensions',
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',

    # Our custom apps
    'core',
    'accounts.apps.AccountsConfig',
    'services',
    'blog',
    'feedback',
    'notifications',
    'contact',
    'legal',
    'newsletter',
    'tshirts',
    'labond_team',
]

# --- MIDDLEWARE ---

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'whitenoise.middleware.WhiteNoiseMiddleware',  # Static file handling
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

# --- URL & WSGI ---

ROOT_URLCONF = 'project_labond.urls'
WSGI_APPLICATION = 'project_labond.wsgi.application'

#  --- TEMPLATES ---

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / "templates"],  # global templates dir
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

#  --- DATABASE ---

DATABASES = {
    'default': {
        'ENGINE': 'engine',  # Dev Database
        'NAME': 'name',
    }
}

#  --- AUTH PASSWORD VALIDATORS ---

AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]

# --- INTERNATIONALIZATION ---

LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'Africa/Nairobi'
USE_I18N = True
USE_TZ = True

#  --- STATIC & MEDIA FILES ---

STATIC_URL = 'static'
STATIC_ROOT = 'static root'
STATICFILES_DIRS = 'static files dir'
MEDIA_URL = 'media url'
MEDIA_ROOT = 'media root'

#  --- DEFAULT FIELD TYPE ---

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

#  --- LOGIN & LOGOUT ---

LOGIN_REDIRECT_URL = "core:homepage"
LOGOUT_REDIRECT_URL = "core:homepage"

#  --- NEWSLETTER SECTION ---

# Development email backend (prints to console)
EMAIL_BACKEND = "django.core.mail.backends.smtp.EmailBackend"

# In production, configure properly:
EMAIL_BACKEND = "django.core.mail.backends.smtp.EmailBackend"
DEFAULT_FROM_EMAIL = "admin_email"

EMAIL_HOST = 'email host'
EMAIL_PORT = 'email port'
EMAIL_USE_TLS = True
EMAIL_HOST_USER = "sender's email"
EMAIL_HOST_PASSWORD = "email host password"
