import json
import shutil
from pathlib import Path

from django.conf import settings
from django.db import migrations

BASE = Path(__file__).resolve().parent.parent
EVENTS = Path(settings.BASE_DIR) / "static" / "images" / "events"


def put(folder, fname):
    """Copy a bundled photo into MEDIA_ROOT/<folder>/ and return its media path."""
    dest = Path(settings.MEDIA_ROOT) / folder
    dest.mkdir(parents=True, exist_ok=True)
    if (EVENTS / fname).exists():
        shutil.copy(EVENTS / fname, dest / fname)
    return f"{folder}/{fname}"


def seed(apps, schema_editor):
    G, P, PP, S, B = (apps.get_model("website", n) for n in
                      ("GalleryPhoto", "Project", "ProjectPhoto", "Service", "BlogPost"))
    data = json.loads((BASE / "seed_data.json").read_text(encoding="utf-8"))

    if not G.objects.exists():
        for i, it in enumerate(data["gallery"], 1):
            G.objects.create(image=put("gallery", it["file"]), category=it["cat"], alt_text=it["alt"], order=i,
                             home_label=it["home_label"], home_order=it["home_order"])
    if not P.objects.exists():
        for p in data["projects"]:
            obj = P.objects.create(slug=p["slug"], client=p["client"], label=p["label"], figure=p["fig"],
                                   heading=p["heading"], body=p["body"], closing=p["closing"],
                                   contributions=p["contributions"], order=p["order"])
            for i, ph in enumerate(p["photos"], 1):
                PP.objects.create(project=obj, image=put("projects", ph["file"]), alt_text=ph["alt"], order=i)
    if not S.objects.exists():
        for s in data["services"]:
            S.objects.create(slug=s["slug"], nav_label=s["nav"], title=s["title"], title_em=s["title_em"],
                             subtitle=s["subtitle"], body=s["body"], provides=s["provides"], tagline=s["tagline"],
                             image=put("services", s["file"]), alt_text=s["alt"], order=s["order"])
    if not B.objects.exists():
        for b in data["posts"]:
            B.objects.create(slug=b["slug"], title=b["title"], category=b["category"], read_minutes=b["read"],
                             excerpt=b["excerpt"], image=put("blog", b["file"]), hero_image=put("blog", b["hero"]),
                             hero_alt=b["hero_alt"], body=b["body"], order=b["order"])


class Migration(migrations.Migration):
    dependencies = [("website", "0004_content")]
    operations = [migrations.RunPython(seed, migrations.RunPython.noop)]
