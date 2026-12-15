from django.db import migrations

TEXTS = {
    "corporate-events": ("Conferences, annual days and awards", "Conferences, annual days, awards"),
    "product-launches": ("Launches that make an unforgettable debut", "Concept, stage and production"),
    "brand-activations": ("Roadshows, mall and showroom campaigns", "Roadshows and mall activations"),
    "mice-events": ("Meetings, incentives, conferences, exhibitions", "Meetings, incentives, conferences"),
    "exhibitions": ("Customised spaces that speak for your brand", "Design, fabrication, installation"),
    "employee-engagement": ("Recognition, celebrations and team building", "Recognition and team building"),
    "special-events": ("Fashion, sports, CSR and cultural shows", "Fashion, sports, CSR, culture"),
    "weddings": ("Personal moments planned with elegance", "Personal, elegant, memorable"),
}


def fill(apps, schema_editor):
    Service = apps.get_model("website", "Service")
    for slug, (tile, menu) in TEXTS.items():
        Service.objects.filter(slug=slug, tile_text="", menu_text="").update(tile_text=tile, menu_text=menu)


class Migration(migrations.Migration):
    dependencies = [("website", "0010_service_texts")]
    operations = [migrations.RunPython(fill, migrations.RunPython.noop)]
