pip3 install -r requirements.txt
python manage.py tailwind install 
python manage.py tailwind build
python manage.py tailwind start 
python manage.py collectstatic
python manage.py migrate