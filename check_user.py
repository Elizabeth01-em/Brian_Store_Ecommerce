import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'brian_store.settings')
django.setup()

from django.contrib.auth.models import User

# Check if user exists
user = User.objects.filter(username='same').first()

if user:
    print(f"✓ User 'same' exists")
    print(f"  Email: {user.email}")
    print(f"  Is superuser: {user.is_superuser}")
    print(f"  Is staff: {user.is_staff}")
    print(f"  Password hash: {user.password}")
    
    # Test password
    if user.check_password('brian@123'):
        print(f"  ✓ Password 'brian@123' is CORRECT")
    else:
        print(f"  ✗ Password 'brian@123' is INCORRECT")
else:
    print(f"✗ User 'same' does NOT exist in the database")
    print(f"  Available users: {list(User.objects.values_list('username', flat=True))}")
