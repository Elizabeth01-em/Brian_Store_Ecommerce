pip3 install -r requirements.txt
python3 manage.py collectstatic --noinput && cp -r staticfiles public/static
python3 manage.py migrate