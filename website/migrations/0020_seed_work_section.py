from django.db import migrations

INTRO = ("At Mellow Outlook Events, every project begins with a vision and ends with an experience that leaves a "
         "lasting impression. Our portfolio reflects our commitment to creativity, meticulous planning, and flawless "
         "execution across corporate events, product launches, exhibitions, and special celebrations. Here are some "
         "of the experiences that define our journey.")
CTA = ("Every memorable experience begins with a conversation.\n\nWhether you're planning a corporate conference, "
       "launching a new product, celebrating a milestone, or creating a one-of-a-kind event, our team is ready to "
       "bring your vision to life with creativity, precision, and passion.")
POINTS = [
    ("Creatively Curated", "From concept development and venue styling to entertainment and production, every element "
     "is carefully curated to create an engaging and memorable experience."),
    ("Meticulously Executed", "Our experienced team manages every stage of the journey with precision, ensuring that "
     "every detail comes together seamlessly on the day that matters most."),
    ("Built on Trust", "Our clients choose us because they know we value professionalism, transparency, reliability, "
     "and long-term relationships as much as successful execution."),
]


def seed(apps, schema_editor):
    WorkSection = apps.get_model("website", "WorkSection")
    ApproachPoint = apps.get_model("website", "ApproachPoint")
    if not WorkSection.objects.exists():
        WorkSection.objects.create(page_intro=INTRO, cta_text=CTA,
                                   cta_highlight="Let's create something extraordinary\u2014together.")
    if not ApproachPoint.objects.exists():
        for i, (title, text) in enumerate(POINTS, 1):
            ApproachPoint.objects.create(title=title, text=text, order=i)


class Migration(migrations.Migration):
    dependencies = [("website", "0019_work_section")]
    operations = [migrations.RunPython(seed, migrations.RunPython.noop)]
