import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'brian_store.settings')
django.setup()

from store.models import Category

print("=" * 60)
print("CATEGORIES IN DATABASE")
print("=" * 60)

for cat in Category.objects.all():
    image_status = "✓ Has image" if cat.image and cat.image.name else "✗ No image"
    image_url = f"({cat.image.url})" if cat.image and cat.image.name else ""
    print(f"{cat.name:<30} {image_status} {image_url}")

print("=" * 60)
