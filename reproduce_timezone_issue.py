import os
import sys
import django
from django.conf import settings
from django.utils import timezone
import datetime

# Set up Django environment
sys.path.append('/repo')
os.environ['DJANGO_SETTINGS_MODULE'] = 'tests.test_settings'
django.setup()

# Create a datetime in the specified timezone
dt = timezone.make_aware(datetime.datetime(2017, 7, 6, 20, 50))

# Simulate the database query
from django.db import connection
from django.db.models.expressions import RawSQL

# Create a raw SQL query to check the date lookup
cursor = connection.cursor()

# Demonstrate the timezone conversion issue
print("Datetime:", dt)
print("Datetime in UTC:", dt.astimezone(timezone.utc))

# Simulate the problematic conversion
print("\nDemonstrating the timezone conversion issue:")
print("1. Global TIME_ZONE:", settings.TIME_ZONE)
print("2. Database TIME_ZONE:", settings.DATABASES['default'].get('TIME_ZONE', 'Not set'))

# Simulate a date lookup with the current implementation
from django.db.models import DateField
from django.db.models.expressions import RawSQL

# Create a raw SQL query to check the date lookup
query = "SELECT (1) AS `a` FROM (SELECT '%s' AS my_datetime_field) AS t WHERE DATE(my_datetime_field) = '%s'" % (
    dt.strftime('%Y-%m-%d %H:%M:%S'), 
    dt.date()
)

print("\nQuery:", query)
cursor.execute(query)
result = cursor.fetchone()
print("Result:", result)

# Demonstrate the timezone conversion problem
print("\nNote: The current implementation always converts from UTC, which may not be correct.")
print("Proposed solution would use the database's configured timezone for conversion.")
