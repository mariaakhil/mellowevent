from django.db import migrations

CATEGORIES = [
    ("corporate", "Corporate"),
    ("launch", "Launches & Exhibitions"),
    ("brand", "Brand Activations"),
    ("live", "Live & Special"),
    ("wedding", "Weddings"),
]


def seed(apps, schema_editor):
    Cat = apps.get_model("website", "GalleryCategory")
    Photo = apps.get_model("website", "GalleryPhoto")
    Section = apps.get_model("website", "GallerySection")
    for i, (slug, name) in enumerate(CATEGORIES, 1):
        Cat.objects.get_or_create(slug=slug, defaults={"name": name, "order": i})
    for photo in Photo.objects.all():
        photo.category_fk = Cat.objects.get(slug=photo.category)
        photo.save(update_fields=["category_fk"])
    if not Section.objects.exists():
        Section.objects.create(
            home_intro="Every photograph tells the story of an idea transformed into an unforgettable experience.",
            page_intro="From corporate conferences and product launches to weddings, exhibitions, brand activations, "
                       "and special celebrations, our gallery showcases the creativity, passion, and precision that "
                       "define every project we undertake.",
            closing_line="Explore the moments that continue to inspire us, and the memories we've had the privilege "
                         "of creating.",
        )


class Migration(migrations.Migration):
    dependencies = [("website", "0014_gallery_sections")]
    operations = [migrations.RunPython(seed, migrations.RunPython.noop)]
