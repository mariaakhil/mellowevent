from django.db import migrations

BODY = (
    "Whether you're planning a corporate conference, product launch, brand activation, exhibition, wedding, or a "
    "private celebration, our team is ready to transform your vision into an unforgettable experience."
    "\n\nWe'd love to hear your ideas and explore how we can bring them to life."
    "\n\nAt Mellow Outlook Events, we believe every occasion deserves to be extraordinary. Through creativity, "
    "precision, and flawless execution, we transform ideas into experiences that leave a lasting impression."
)


def seed(apps, schema_editor):
    ContactSection = apps.get_model("website", "ContactSection")
    if not ContactSection.objects.exists():
        ContactSection.objects.create(
            banner_text="Every memorable experience begins with a conversation.", body=BODY)


class Migration(migrations.Migration):
    dependencies = [("website", "0017_contact_page")]
    operations = [migrations.RunPython(seed, migrations.RunPython.noop)]
