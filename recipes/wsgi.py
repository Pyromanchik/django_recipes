import os
from django.core.wsgi import get_wsgi_application

# Указываем модуль настроек
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'recipes.settings')

# Создаём WSGI-приложение
application = get_wsgi_application()