import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'brian_store.settings')
django.setup()

from django.contrib.auth.models import User

# Delete existing user
if User.objects.filter(username='same').exists():
    User.objects.filter(username='same').delete()
    print("✓ Deleted existing 'same' user")

# Create new superuser with proper password hashing
user = User.objects.create_superuser(
    username='same',
    email='info@brianstore.info',
    password='brian@123'
)

print(f"✓ Created superuser 'same'")
print(f"  Email: {user.email}")
print(f"  Password hash: {user.password}")

# Verify password works
if user.check_password('brian@123'):
    print(f"  ✓ Password verification: SUCCESS")
