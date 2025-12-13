from django.core.management.base import BaseCommand
from django.core.files.base import ContentFile
from store.models import Category
from PIL import Image
from io import BytesIO


class Command(BaseCommand):
    help = 'Seed database with sample categories and images'

    def handle(self, *args, **options):
        categories_data = [
            {'name': 'Electronics', 'color': (52, 152, 219)},
            {'name': 'Fashion', 'color': (231, 76, 60)},
            {'name': 'Home & Garden', 'color': (46, 204, 113)},
            {'name': 'Sports', 'color': (155, 89, 182)},
            {'name': 'Books', 'color': (241, 196, 15)},
            {'name': 'Toys', 'color': (26, 188, 156)},
        ]

        for cat_data in categories_data:
            # Check if category already exists
            if Category.objects.filter(name=cat_data['name']).exists():
                self.stdout.write(
                    self.style.WARNING(f'Category "{cat_data["name"]}" already exists. Skipping.')
                )
                continue

            # Generate a simple colored image
            img = Image.new('RGB', (200, 200), color=cat_data['color'])
            
            # Save image to BytesIO
            img_io = BytesIO()
            img.save(img_io, format='PNG')
            img_io.seek(0)

            # Create category
            category = Category(name=cat_data['name'])
            category.image.save(
                f"{cat_data['name'].lower().replace(' ', '_')}.png",
                ContentFile(img_io.getvalue()),
                save=True
            )

            self.stdout.write(
                self.style.SUCCESS(f'Created category "{cat_data["name"]}" with image')
            )

        self.stdout.write(
            self.style.SUCCESS('Successfully seeded categories with images')
        )
