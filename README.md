# Back-end-Development-Capstone
Djirection is a Django concert site based on IBM Skills Network sfvih-Back-end-Development-Capstone. It connects a Flask photo gallery and a MongoDB song catalogue to a Django application with signup, login, lyrics dialogs, admin-managed concerts and one RSVP per user and show.

## Environment Setup

Use Python 3.12 and install the dependencies in a virtual environment. Start Songs on port 5000 and Pictures on 8080. For remote services set SONGS_URL and PICTURES_URL to complete collection endpoints ending in /song and /picture. The gallery caches the ten starter dummyimage assets locally.

    python -m venv .venv
    source .venv/bin/activate
    python -m pip install -r requirements.txt
    export DJANGO_SECRET_KEY=$(openssl rand -hex 32)
    python manage.py migrate
    python manage.py collectstatic --noinput
    python manage.py createsuperuser
    python manage.py runserver

Visit http://127.0.0.1:8000/ and create concerts under /admin/. The container entrypoint loads three demonstration concert dates and optionally provisions an admin via DJANGO_SUPERUSER_PASSWORD. Use the supplied manifest with NAMESPACE replaced by the registry namespace and a concert-settings secret containing the service URLs, secret key and admin password. Set ALLOWED_HOSTS if the lab uses another hostname. The single pod uses temporary SQLite storage for the lab. Use persistent storage before retaining real records.

## Verify the application

Run `python manage.py check` and `python manage.py test`. Open `/songs` and select a title to read its lyrics. Open `/photos` to browse one event at a time. Both addresses also accept a trailing slash.

Use `/admin/` to sign in to Django administration. After signing in on the site, open `/concerts/` to see concert dates and save or change an RSVP. The previous response is replaced if the same user answers again for a show.

## Source services

- [Pictures](https://github.com/mohamedmostafafinancial-dotcom/Back-End-Development-Pictures/blob/main/README.md)
- [Songs](https://github.com/mohamedmostafafinancial-dotcom/Back-End-Development-Songs/blob/main/README.md)
