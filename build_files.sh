pip3 install -r requirements.txt
python manage.py tailwind install --noinput
python manage.py tailwind build --noinput
python manage.py tailwind start --noinput
python manage.py collectstatic --noinput
python manage.py migrate --noinput