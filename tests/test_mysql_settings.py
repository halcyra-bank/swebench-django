SECRET_KEY = 'test_secret_key'
INSTALLED_APPS = [
    'django.contrib.contenttypes',
]
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'testdb',
        'USER': 'root',
        'PASSWORD': '',
        'HOST': 'localhost',
        'TIME_ZONE': 'Europe/Paris',
    }
}
USE_TZ = True
TIME_ZONE = 'Europe/Paris'
