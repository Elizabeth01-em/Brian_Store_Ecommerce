#!/bin/bash
set -e

# Install Python dependencies
pip3 install -r requirements.txt

# Run migrations
python3 manage.py migrate --noinput

# Collect static files for production
python3 manage.py collectstatic --noinput

echo "Build completed successfully!"