import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'brian_store.settings')
django.setup()

from django.conf import settings

print("=" * 60)
print("STORAGE CONFIGURATION DEBUG")
print("=" * 60)
print(f"DEBUG: {settings.DEBUG}")
print(f"VERCEL env: {os.getenv('VERCEL', 'NOT SET')}")
print(f"ENVIRONMENT: {os.getenv('ENVIRONMENT', 'NOT SET')}")
print(f"CLOUDINARY_CLOUD_NAME: {settings.CLOUDINARY_CLOUD_NAME}")
print(f"DEFAULT_FILE_STORAGE: {settings.DEFAULT_FILE_STORAGE}")
print(f"MEDIA_URL: {settings.MEDIA_URL}")
print(f"Storage Backend: {settings.STORAGES['default']['BACKEND']}")
print("=" * 60)
