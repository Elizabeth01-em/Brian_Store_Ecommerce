pip3 install -r requirements.txt
python3 manage.py migrate
python3 manage.py collectstatic --noinput

# Create superuser if it doesn't exist
python3 manage.py shell << END
from django.contrib.auth import get_user_model
User = get_user_model()
if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser('admin', 'admin@example.com', 'admin@123')
    print("Superuser 'admin' created successfully!")
else:
    print("Superuser 'admin' already exists!")
END