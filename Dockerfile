FROM python:3.12-slim
WORKDIR /app
ENV PYTHONDONTWRITEBYTECODE=1 DB_PATH=/tmp/djirection.sqlite3
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
RUN python manage.py collectstatic --noinput
USER 1001
EXPOSE 8000
ENTRYPOINT ["sh","entrypoint.sh"]
CMD ["gunicorn","--bind","0.0.0.0:8000","django_concert.wsgi:application"]
