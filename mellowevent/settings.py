import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

SECRET_KEY = os.environ.get("DJANGO_SECRET_KEY", "dev-only-change-me-before-going-live")
DEBUG = os.environ.get("DJANGO_DEBUG", "1") == "1"
ALLOWED_HOSTS = os.environ.get("DJANGO_ALLOWED_HOSTS", "localhost,127.0.0.1").split(",")

INSTALLED_APPS = [
    "unfold",
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "website",
]

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

ROOT_URLCONF = "mellowevent.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [BASE_DIR / "templates" / "pages", BASE_DIR / "templates"],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.debug",
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
                "website.context_processors.nav_services",
            ],
        },
    },
]

WSGI_APPLICATION = "mellowevent.wsgi.application"

# MySQL database "mellowevent" created in XAMPP (phpMyAdmin).
# XAMPP defaults: user root, empty password, port 3306. Override with env vars if yours differ.
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.mysql",
        "NAME": os.environ.get("DB_NAME", "mellowevent"),
        "USER": os.environ.get("DB_USER", "root"),
        "PASSWORD": os.environ.get("DB_PASSWORD", ""),
        "HOST": os.environ.get("DB_HOST", "127.0.0.1"),
        "PORT": os.environ.get("DB_PORT", "3306"),
        "OPTIONS": {"charset": "utf8mb4"},
    }
}

AUTH_PASSWORD_VALIDATORS = [
    {"NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"},
    {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator"},
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
    {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},
]

LANGUAGE_CODE = "en-us"
TIME_ZONE = "Asia/Kolkata"
USE_I18N = True
USE_TZ = True

STATIC_URL = "static/"
STATICFILES_DIRS = [BASE_DIR / "static"]
STATIC_ROOT = BASE_DIR / "staticfiles"

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

MEDIA_URL = "media/"
MEDIA_ROOT = BASE_DIR / "media"

# ---- Admin theme (django-unfold) ----
from django.templatetags.static import static  # noqa: E402
from django.urls import reverse_lazy  # noqa: E402

UNFOLD = {
    "SITE_TITLE": "Mellow Admin",
    "SITE_HEADER": "Mellow Outlook Events",
    "SITE_SUBHEADER": "Website control panel",
    "SITE_URL": "/",
    "SITE_ICON": {"light": lambda request: static("images/favicon.png"), "dark": lambda request: static("images/favicon.png")},
    "SITE_FAVICONS": [{"rel": "icon", "sizes": "32x32", "type": "image/png", "href": lambda request: static("images/favicon.png")}],
    "SITE_LOGO": {
        "light": lambda request: static("images/logo-word.png"),
        "dark": lambda request: static("images/logo-word-light.png"),
    },
    "STYLES": [lambda request: static("admin_theme/unfold-custom.css")],
    "LOGIN": {"image": lambda request: static("images/events/stage-celestia.jpg")},
    "SHOW_HISTORY": True,
    "SHOW_VIEW_ON_SITE": True,
    "DASHBOARD_CALLBACK": "website.admin.dashboard.dashboard_callback",
    "COLORS": {
        "primary": {
            "50": "oklch(98.7% .022 95.277)",
            "100": "oklch(96.2% .059 95.617)",
            "200": "oklch(92.4% .12 95.746)",
            "300": "oklch(87.9% .169 91.605)",
            "400": "oklch(82.8% .189 84.429)",
            "500": "oklch(79.5% .184 86.047)",
            "600": "oklch(68.1% .162 75.834)",
            "700": "oklch(55.4% .135 66.442)",
            "800": "oklch(47.6% .114 61.907)",
            "900": "oklch(42.1% .095 57.708)",
            "950": "oklch(28.6% .066 53.813)",
        },
    },
    "SIDEBAR": {
        "show_search": True,
        "show_all_applications": False,
        "navigation": [
            {
                "title": "Overview",
                "separator": False,
                "items": [
                    {"title": "Dashboard", "icon": "dashboard", "link": reverse_lazy("admin:index")},
                    {"title": "Enquiries", "icon": "mail", "link": reverse_lazy("admin:website_enquiry_changelist")},
                    {"title": "Contact page text", "icon": "contact_page", "link": reverse_lazy("admin:website_contactsection_changelist")},
                ],
            },
            {
                "title": "Home page",
                "separator": True,
                "items": [
                    {"title": "Hero text", "icon": "title", "link": reverse_lazy("admin:website_herosection_changelist")},
                    {"title": "Hero slides", "icon": "slideshow", "link": reverse_lazy("admin:website_heroslide_changelist")},
                    {"title": "Hero figures", "icon": "123", "link": reverse_lazy("admin:website_herostat_changelist")},
                    {"title": "Hero ribbon", "icon": "view_carousel", "link": reverse_lazy("admin:website_herotickeritem_changelist")},
                ],
            },
            {
                "title": "Website content",
                "separator": True,
                "items": [
                    {"title": "Work stories", "icon": "work", "link": reverse_lazy("admin:website_project_changelist")},
                    {"title": "Work text", "icon": "edit_note", "link": reverse_lazy("admin:website_worksection_changelist")},
                    {"title": "Work approach", "icon": "route", "link": reverse_lazy("admin:website_approachpoint_changelist")},
                    {"title": "About page", "icon": "info", "link": reverse_lazy("admin:website_aboutpage_changelist")},
                    {"title": "About: what sets us apart", "icon": "star", "link": reverse_lazy("admin:website_aboutreason_changelist")},
                    {"title": "Why choose us", "icon": "verified", "link": reverse_lazy("admin:website_whysection_changelist")},
                    {"title": "Why us cards", "icon": "checklist", "link": reverse_lazy("admin:website_whyreason_changelist")},
                    {"title": "Services", "icon": "celebration", "link": reverse_lazy("admin:website_service_changelist")},
                    {"title": "Gallery photos", "icon": "photo_library", "link": reverse_lazy("admin:website_galleryphoto_changelist")},
                    {"title": "Gallery categories", "icon": "category", "link": reverse_lazy("admin:website_gallerycategory_changelist")},
                    {"title": "Gallery text", "icon": "edit_note", "link": reverse_lazy("admin:website_gallerysection_changelist")},
                    {"title": "Blog posts", "icon": "article", "link": reverse_lazy("admin:website_blogpost_changelist")},
                ],
            },
            {
                "title": "Users",
                "separator": True,
                "items": [
                    {"title": "Users", "icon": "person", "link": reverse_lazy("admin:auth_user_changelist")},
                    {"title": "Groups", "icon": "group", "link": reverse_lazy("admin:auth_group_changelist")},
                ],
            },
        ],
    },
}
