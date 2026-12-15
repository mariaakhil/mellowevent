from django.db import migrations

STATS = [
    ("1,000+", 1000, "Experiences delivered"),
    ("10+ Years", None, "Of Bringing Ideas to Life"),
    ("25+", 25, "Corporate clients served"),
    ("4,000+", 4000, "Guests at a single experience"),
]
TICKER = ["Corporate Events", "Product Launches", "Employee Engagement", "MICE Events", "Brand Activations",
          "Marketing & BTL Campaigns", "Roadshows", "Exhibitions & Stalls", "Fashion Shows", "Special Events",
          "Weddings"]


def seed(apps, schema_editor):
    HeroStat = apps.get_model("website", "HeroStat")
    Ticker = apps.get_model("website", "HeroTickerItem")
    if not HeroStat.objects.exists():
        for i, (value, count, label) in enumerate(STATS, 1):
            HeroStat.objects.create(value=value, count_to=count, label=label, order=i)
    if not Ticker.objects.exists():
        for i, text in enumerate(TICKER, 1):
            Ticker.objects.create(text=text, order=i)


class Migration(migrations.Migration):
    dependencies = [("website", "0008_hero_stats_ticker")]
    operations = [migrations.RunPython(seed, migrations.RunPython.noop)]
