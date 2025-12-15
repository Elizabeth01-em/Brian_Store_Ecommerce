from django.core.management.base import BaseCommand
from django.contrib.auth.models import User


class Command(BaseCommand):
    help = "Create a superuser with predefined credentials for production"

    def add_arguments(self, parser):
        parser.add_argument(
            "--username",
            type=str,
            default="same",
            help="Username for the superuser (default: same)",
        )
        parser.add_argument(
            "--email",
            type=str,
            default="info@brianstore.info",
            help="Email for the superuser (default: info@brianstore.info)",
        )
        parser.add_argument(
            "--password",
            type=str,
            default="brian@123",
            help="Password for the superuser (default: brian@123)",
        )

    def handle(self, *args, **options):
        username = options["username"]
        email = options["email"]
        password = options["password"]

        # Check if user already exists
        if User.objects.filter(username=username).exists():
            self.stdout.write(
                self.style.WARNING(f"Superuser '{username}' already exists!")
            )
            return

        # Create superuser
        user = User.objects.create_superuser(username, email, password)
        self.stdout.write(
            self.style.SUCCESS(
                f"✓ Superuser '{username}' created successfully!"
                f"\n  Email: {email}"
                f"\n  Password: (hidden)"
            )
        )
