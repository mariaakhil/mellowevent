from django.db import migrations

INTRO = ("At Mellow Outlook Events, we understand that every organisation has unique goals and every event deserves "
         "a personalised approach. Our team combines creative thinking, strategic planning, and seamless execution "
         "to deliver corporate experiences that engage audiences, strengthen relationships, and leave lasting "
         "impressions.")
REASONS = [
    ("A personal", "approach", "We don't believe in one-size-fits-all solutions. Every celebration, conference, product "
     "launch, exhibition, and brand activation is thoughtfully designed around our client's vision, objectives, and audience."),
    ("End-to-end", "solutions", "We offer comprehensive end-to-end experience solutions, managing every stage of the "
     "journey\u2014from concept development and creative strategy to venue selection, production, logistics, guest "
     "management, technical support, and on-site coordination."),
    ("Proven", "expertise", "A decade+ of crafting events and creating connections, 1000+ experiences delivered and "
     "25+ corporate clients served."),
    ("Flawless", "execution", "Our experienced team manages every stage of the journey with precision, ensuring that "
     "every detail comes together seamlessly on the day that matters most."),
]


def seed(apps, schema_editor):
    WhySection = apps.get_model("website", "WhySection")
    WhyReason = apps.get_model("website", "WhyReason")
    if not WhySection.objects.exists():
        WhySection.objects.create(intro=INTRO)
    if not WhyReason.objects.exists():
        for i, (t, em, text) in enumerate(REASONS, 1):
            WhyReason.objects.create(title=t, title_em=em, text=text, order=i)


class Migration(migrations.Migration):
    dependencies = [("website", "0012_why")]
    operations = [migrations.RunPython(seed, migrations.RunPython.noop)]
