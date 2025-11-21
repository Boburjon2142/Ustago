# USTAGO (Django)

Minimal usta-mijoz platformasi: roli bo'lgan foydalanuvchilar, usta profili va portfolio, buyurtmalar, ariza berish va tanlash, baholashlar hamda oddiy dashboardlar.

## Talablar
- Python 3.10+
- SQLite (default)
- Django 4.2

## O'rnatish (lokal)
1. Virtualenv yarating:  
   `python -m venv venv && source venv/bin/activate` (Windows: `venv\Scripts\activate`)
2. Kutubxonalarni o'rnating:  
   `pip install -r requirements.txt`
3. `.env` faylini yarating: `.env.example` ni `.env` ga ko'chirib, `SECRET_KEY`, `DEBUG`, `ALLOWED_HOSTS` ni to'ldiring.
4. Migratsiyalarni yarating va qo'llang:  
   `python manage.py makemigrations`  
   `python manage.py migrate`
5. Superuser yarating:  
   `python manage.py createsuperuser`
6. Statiklarni yig'ing (zarurat bo'lsa):  
   `python manage.py collectstatic`
7. Lokal server:  
   `python manage.py runserver`

## Muhim sozlamalar
- `DEBUG` `.env` dan olinadi, default `False`.
- `STATIC_ROOT=staticfiles`, `MEDIA_ROOT=media`.
- WhiteNoise ulangan (`whitenoise.middleware.WhiteNoiseMiddleware` va `CompressedManifestStaticFilesStorage`).
- `AUTH_USER_MODEL=accounts.CustomUser` (role: `master`/`client`).

## PythonAnywhere deploy (6 qadam)
1. Repoga yuklang yoki klon qiling: `/home/<user>/<project>/`.
2. Virtualenv yarating va faollashtiring: `python -m venv venv && source venv/bin/activate`.
3. Kutubxonalarni o'rnating: `pip install -r requirements.txt`.
4. Statiklarni yig'ing: `python manage.py collectstatic`.
5. WSGI faylini sozlang: `os.environ["DJANGO_SETTINGS_MODULE"] = "ustagoo.settings"` va `.env` ni yuklash (python-dotenv bilan), `sys.path` ga project bazasini qo'shing, `application = get_wsgi_application()`.
6. `.env` ni joylang (SECRET_KEY, ALLOWED_HOSTS, DEBUG=False) va PythonAnywhere web app-ni restart qiling. Statik va media manzillarini paneldan ko'rsating (`/static/ -> staticfiles/`, `/media/ -> media/`).

## Ilova ro'yxati
- `accounts`: CustomUser (role), ro'yxatdan o'tish, login/logout.
- `masters`: usta profiling, xizmat turlari, portfolio yuklash va dashboard.
- `orders`: buyurtma yaratish (mijoz), ustaning ariza berishi, mijozning tanlashi.
- `reviews`: ish tugagach reyting va izoh.
- `core`: bosh sahifa va routing.
