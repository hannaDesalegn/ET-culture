# Deploy on PythonAnywhere (free)

Your site will be at `https://USERNAME.pythonanywhere.com`. Replace `USERNAME` everywhere below.

## 1. Account
Sign up at pythonanywhere.com with the free "Beginner" plan. Your username becomes the site address.

## 2. Get the code (Consoles tab, start a Bash console)

If the repo is public:
```bash
git clone https://github.com/hannaDesalegn/ET-culture.git et-culture
```
If it stays private, create a GitHub fine-grained token with read-only access to this one repo, then:
```bash
git clone https://hannaDesalegn:TOKEN@github.com/hannaDesalegn/ET-culture.git et-culture
```

Then:
```bash
cd et-culture
python3.12 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
mkdir -p media
python manage.py migrate
python manage.py seed_cultures
python manage.py collectstatic --noinput
python manage.py createsuperuser
python -c "import secrets; print(secrets.token_urlsafe(50))"   # copy this for step 3
```

## 3. Web app (Web tab)
1. Add a new web app, choose **Manual configuration**, **Python 3.12**.
2. Source code: `/home/USERNAME/et-culture`
3. Virtualenv: `/home/USERNAME/et-culture/venv`
4. Open the **WSGI configuration file** link, delete everything, paste (the secret key lives in `~/.et_secret`, created with
   `python -c "import secrets; print(secrets.token_urlsafe(50))" > ~/.et_secret && chmod 600 ~/.et_secret`):

```python
import os
import sys

sys.path.insert(0, "/home/USERNAME/et-culture/venv/lib/python3.12/site-packages")
path = "/home/USERNAME/et-culture"
if path not in sys.path:
    sys.path.insert(0, path)

os.environ["DJANGO_SETTINGS_MODULE"] = "config.settings"
os.environ["DJANGO_DEBUG"] = "0"
os.environ["SERVE_FILES"] = "1"
with open("/home/USERNAME/.et_secret") as f:
    os.environ["DJANGO_SECRET_KEY"] = f.read().strip()

from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
```

`SERVE_FILES=1` makes Django serve `/static/` and `/media/` itself, so no static file mappings are needed.
For heavier traffic, add mappings instead (`/static/` to `staticfiles`, `/media/` to `media`) and remove that line.

5. Press **Reload**.

## 4. Check
- `https://USERNAME.pythonanywhere.com/` loads the peoples
- `/submit/` accepts a test upload
- `/admin/` approves it, then it shows in `/gallery/` and `/slideshow/`

## Updating later
```bash
cd ~/et-culture && source venv/bin/activate
git pull
python manage.py migrate
python manage.py collectstatic --noinput
```
Then Reload on the Web tab.

## Limits of the free plan
- 512 MB disk: videos are capped at 30 MB each. Watch the Files tab if many videos come in.
- Log in once every 3 months to keep the site running.
