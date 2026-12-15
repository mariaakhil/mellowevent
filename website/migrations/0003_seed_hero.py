import shutil
from pathlib import Path

from django.conf import settings
from django.db import migrations

SLIDES = [
    ("Corporate Events", "Conferences, annual days, award functions", "Corporate", "conclave-group.jpg",
     "Delegates gathered on stage at the Trailblazers annual sales conclave"),
    ("Product Launches", "Because every great product deserves an unforgettable debut", "Launches", "launch-audience.jpg",
     "Large audience watching a launch presentation inside an event tent"),
    ("Brand Activations", "Turning audiences into loyal advocates", "Brands", "roadshow-drummers.jpg",
     "Drummers performing outside a new restaurant on a red carpet"),
    ("Weddings", "Celebrating life's most cherished moments", "Weddings", "wedding-mandap.jpg",
     "Waterside wedding mandap decorated with hanging flowers"),
]


def seed(apps, schema_editor):
    HeroSection = apps.get_model("website", "HeroSection")
    HeroSlide = apps.get_model("website", "HeroSlide")
    if not HeroSection.objects.exists():
        HeroSection.objects.create(
            lead="We are more than event managers. We are experience designers, transforming visions "
                 "into immersive moments that captivate audiences and leave lasting impressions.")
    src_dir = Path(settings.BASE_DIR) / "static" / "images" / "events"
    out_dir = Path(settings.MEDIA_ROOT) / "hero"
    out_dir.mkdir(parents=True, exist_ok=True)
    if HeroSlide.objects.exists():
        return
    for i, (title, caption, tab, fname, alt) in enumerate(SLIDES, 1):
        if (src_dir / fname).exists():
            shutil.copy(src_dir / fname, out_dir / fname)
        HeroSlide.objects.create(title=title, caption=caption, tab_label=tab,
                                 image=f"hero/{fname}", alt_text=alt, order=i)


class Migration(migrations.Migration):
    dependencies = [("website", "0002_hero")]
    operations = [migrations.RunPython(seed, migrations.RunPython.noop)]
