import json
import shutil
from pathlib import Path

from django.conf import settings
from django.db import migrations

BASE = Path(__file__).resolve().parent.parent
EVENTS = Path(settings.BASE_DIR) / "static" / "images" / "events"


def put(fname):
    dest = Path(settings.MEDIA_ROOT) / "about"
    dest.mkdir(parents=True, exist_ok=True)
    if (EVENTS / fname).exists():
        shutil.copy(EVENTS / fname, dest / fname)
    return f"about/{fname}"


def seed(apps, schema_editor):
    AboutPage = apps.get_model("website", "AboutPage")
    AboutReason = apps.get_model("website", "AboutReason")
    d = json.loads((BASE / "about_seed.json").read_text(encoding="utf-8"))
    if not AboutPage.objects.exists():
        main, small = d["imgs"][0], d["imgs"][1]
        AboutPage.objects.create(
            photo_main=put(main["file"]), photo_main_alt=main["alt"],
            photo_small=put(small["file"]), photo_small_alt=small["alt"],
            statement=d["statement"], who_body=d["who_body"],
            vision_lead=d["vision_lead"], vision_text=d["vision_text"],
            mission_lead=d["mission_lead"], mission_points=d["mission_points"],
        )
    if not AboutReason.objects.exists():
        for i, r in enumerate(d["reasons"], 1):
            AboutReason.objects.create(title=r["title"], title_em=r["em"], text=r["text"], order=i)


class Migration(migrations.Migration):
    dependencies = [("website", "0021_about_page")]
    operations = [migrations.RunPython(seed, migrations.RunPython.noop)]
