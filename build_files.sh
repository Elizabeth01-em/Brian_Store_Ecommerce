pip3 install -r requirements.txt
python3 manage.py tailwind install 
python3 manage.py tailwind build
python3 manage.py tailwind start
python3 manage.py collectstatic
python3 manage.py migrate