# Mellow Outlook Events - Django project

1. Start **Apache and MySQL** in XAMPP (database `mellowevent` already created).
2. `pip install -r requirements.txt`
3. `python manage.py migrate`
4. `python manage.py createsuperuser`  (to log in at /admin/ and read enquiries)
5. `python manage.py runserver` -> http://127.0.0.1:8000/

DB settings are in `mellowevent/settings.py` (XAMPP defaults: user `root`, no password).
Override with env vars `DB_NAME`, `DB_USER`, `DB_PASSWORD`, `DB_HOST`, `DB_PORT`.

Contact form submissions are saved to the `Enquiry` table and shown in the admin.
Templates: `templates/base.html` (header/footer) + `templates/pages/*.html`. Assets: `static/`.

## Editing content (admin)
Hero section and slides, Our work stories (with photos), Services, Gallery photos, Blog posts and
Enquiries are all managed at /admin/. Uploaded photos go to `media/`. The About page and the
"By the numbers" figures are still written in the templates.
