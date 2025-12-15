#!/usr/bin/env python
"""
Deploy script for production - runs migrations and creates superuser
Run this on Vercel deployment using: python deploy.py
"""
import os
import django
import sys
from pathlib import Path

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'brian_store.settings')
django.setup()

from django.core.management import call_command
from django.contrib.auth.models import User


def main():
    print("=" * 60)
    print("PRODUCTION DEPLOYMENT SCRIPT")
    print("=" * 60)
    
    # Run migrations
    print("\n[1/2] Running migrations...")
    try:
        call_command('migrate', verbosity=1)
        print("✓ Migrations completed successfully")
    except Exception as e:
        print(f"✗ Migration error: {e}")
        sys.exit(1)
    
    # Create superuser if it doesn't exist
    print("\n[2/2] Creating superuser...")
    try:
        call_command('create_superuser', 
                    username='same',
                    email='info@brianstore.info',
                    password='brian@123',
                    verbosity=1)
        print("✓ Superuser setup completed")
    except Exception as e:
        print(f"✗ Superuser creation error: {e}")
        sys.exit(1)
    
    print("\n" + "=" * 60)
    print("DEPLOYMENT COMPLETE")
    print("=" * 60)
    print("\nLogin credentials:")
    print("  URL: https://brian-store-ecommerce.vercel.app/accounts/login/")
    print("  Username: same")
    print("  Password: brian@123")
    print("  Email: info@brianstore.info")


if __name__ == '__main__':
    main()
