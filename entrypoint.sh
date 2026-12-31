#!/bin/sh
set -eu
: "${DJANGO_SECRET_KEY:?Set DJANGO_SECRET_KEY}"
python manage.py migrate --noinput
if [ -n "${DJANGO_SUPERUSER_PASSWORD:-}" ]; then
 python manage.py shell -c 'from django.contrib.auth.models import User; import os; User.objects.filter(username="admin").exists() or User.objects.create_superuser("admin","",os.environ["DJANGO_SUPERUSER_PASSWORD"])'
fi
python manage.py shell -c 'from concert.models import Concert
for i,city in enumerate(["Jeddah","Cairo","London"]): Concert.objects.get_or_create(city=city,concert_name="Horizon Tour · "+city,date=f"2027-0{i+3}-14",duration=2)'
exec "$@"
