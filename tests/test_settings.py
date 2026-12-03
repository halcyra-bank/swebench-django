SECRET_KEY = 'test_secret_key'
INSTALLED_APPS = [
    'django.contrib.contenttypes',
]
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': ':memory:',
    }
}
USE_TZ = True
TIME_ZONE = 'Europe/Paris'
