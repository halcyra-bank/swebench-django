# Define routers for testing
class CustomRouter:
    def allow_migrate(self, db, app_label, model_name=None, **hints):
        if db == 'default':
            return True
        return False

class NoneRouter:
    def allow_migrate(self, db, app_label, model_name=None, **hints):
        return None  # Should fall through to next router

class BlockAllRouter:
    def allow_migrate(self, db, app_label, model_name=None, **hints):
        return False  # Should block all migrations

import django
from django.conf import settings
from django.db import migrations, models
from django.db.migrations.recorder import MigrationRecorder
from django.db import connections

# Configure Django settings
settings.configure(
    DATABASES={
        'default': {
            'ENGINE': 'django.db.backends.sqlite3',
            'NAME': 'default.db',
        },
        'other': {
            'ENGINE': 'django.db.backends.sqlite3',
            'NAME': 'other.db',
        },
    },
    DATABASE_ROUTERS=[BlockAllRouter()],  # Should block all migrations
    INSTALLED_APPS=['django.db.migrations'],
)

django.setup()

# Test with 'other' database (should not create table or records)
other_recorder = MigrationRecorder(connections['other'])
print("Testing 'other' database...")
print("Calling ensure_schema()...")
other_recorder.ensure_schema()
print(f"Table exists in 'other': {other_recorder.has_table()}")

print("\nTesting record_applied on 'other'...")
other_recorder.record_applied('app1', 'migration1')
print(f"Applied migrations in 'other': {other_recorder.applied_migrations()}")

print("\nTesting record_unapplied on 'other'...")
other_recorder.record_unapplied('app1', 'migration1')
print(f"Applied migrations in 'other': {other_recorder.applied_migrations()}")

# Test with 'default' database (should work normally)
default_recorder = MigrationRecorder(connections['default'])
print("\nTesting 'default' database...")
print("Calling ensure_schema()...")
default_recorder.ensure_schema()
print(f"Table exists in 'default': {default_recorder.has_table()}")

print("\nTesting record_applied on 'default'...")
default_recorder.record_applied('app1', 'migration1')
print(f"Applied migrations in 'default': {list(default_recorder.applied_migrations().keys())}")

print("\nTesting record_unapplied on 'default'...")
default_recorder.record_unapplied('app1', 'migration1')
print(f"Applied migrations in 'default': {list(default_recorder.applied_migrations().keys())}")

print("\nTesting flush on both databases...")
other_recorder.flush()
default_recorder.flush()
print(f"Applied migrations in 'other': {other_recorder.applied_migrations()}")
print(f"Applied migrations in 'default': {default_recorder.applied_migrations()}")