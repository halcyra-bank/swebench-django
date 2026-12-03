from django.conf import settings
from django.utils.translation import gettext_lazy as _
from django.utils import formats
import django

# Configure minimal Django settings
settings.configure(
    USE_L10N=True,
    USE_I18N=True,
    LANGUAGE_CODE='en',
    LANGUAGES=[('en', 'English')],
    INSTALLED_APPS=[],
    MIDDLEWARE=[],
)

# Initialize Django
django.setup()

# Test cases
test_cases = [
    ('DATE_FORMAT', "Regular string"),
    (_('DATE_FORMAT'), "Lazy string"),
    (_('DATETIME_FORMAT'), "Another lazy string"),
    (_('INVALID_FORMAT'), "Invalid format name"),
    ('', "Empty string"),
    (_(''), "Empty lazy string"),
]

for format_type, desc in test_cases:
    print(f"\nTesting {desc}:")
    try:
        result = formats.get_format(format_type)
        print(f"Result: {result}")
    except Exception as e:
        print(f"Error: {e}")