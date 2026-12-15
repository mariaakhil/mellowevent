import json
from pathlib import Path

from django.db import migrations

BASE = Path(__file__).resolve().parent.parent


def fill(apps, schema_editor):
    G = apps.get_model("website", "GalleryPhoto")
    B = apps.get_model("website", "BlogPost")
    data = json.loads((BASE / "seed_data.json").read_text(encoding="utf-8"))
    caps = {it["file"]: it["caption"] for it in data["gallery"]}
    for g in G.objects.all():
        name = g.image.name.split("/")[-1]
        if not g.caption and name in caps:
            g.caption = caps[name]
            g.save(update_fields=["caption"])
    for p in data["posts"]:
        B.objects.filter(slug=p["slug"], short_title="").update(short_title=p["short_title"])


class Migration(migrations.Migration):
    dependencies = [("website", "0006_caption_short_title")]
    operations = [migrations.RunPython(fill, migrations.RunPython.noop)]
