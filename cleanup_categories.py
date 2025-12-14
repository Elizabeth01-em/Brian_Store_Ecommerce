import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'brian_store.settings')
django.setup()

from store.models import Category

count = 0
for cat in Category.objects.all():
    if cat.image and not cat.image.name:
        cat.image = None
        cat.save()
        count += 1

print(f'Cleaned up {count} categories')
