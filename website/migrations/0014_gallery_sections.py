import django.db.models.deletion
from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [("website", "0013_seed_why")]

    operations = [
        migrations.CreateModel(
            name="GalleryCategory",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("name", models.CharField(max_length=60)),
                ("slug", models.SlugField(unique=True)),
                ("order", models.PositiveIntegerField(default=0)),
                ("is_active", models.BooleanField(default=True)),
            ],
            options={"verbose_name_plural": "gallery categories", "ordering": ["order", "id"]},
        ),
        migrations.CreateModel(
            name="GallerySection",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("home_label", models.CharField(default="Gallery", max_length=60, verbose_name="home: small heading")),
                ("home_heading", models.CharField(default="Moments", max_length=80, verbose_name="home: heading")),
                ("home_heading_em", models.CharField(default="we've brought to life", max_length=80, verbose_name="home: heading (highlighted part)")),
                ("home_intro", models.CharField(max_length=250, verbose_name="home: intro")),
                ("home_button", models.CharField(default="View Full Gallery", max_length=40, verbose_name="home: button text")),
                ("page_label", models.CharField(default="Our gallery", max_length=60, verbose_name="gallery page: small heading")),
                ("page_heading", models.CharField(default="Moments", max_length=80, verbose_name="gallery page: heading")),
                ("page_heading_em", models.CharField(default="we've brought to life", max_length=80, verbose_name="gallery page: heading (highlighted part)")),
                ("page_intro", models.TextField(verbose_name="gallery page: intro")),
                ("closing_line", models.CharField(max_length=250, verbose_name="gallery page: closing line")),
                ("closing_button", models.CharField(default="Create Yours With Us", max_length=40, verbose_name="gallery page: closing button text")),
            ],
            options={"verbose_name": "gallery section text", "verbose_name_plural": "gallery section text"},
        ),
        migrations.AddField(
            model_name="galleryphoto",
            name="category_fk",
            field=models.ForeignKey(null=True, on_delete=django.db.models.deletion.PROTECT, related_name="photos", to="website.gallerycategory"),
        ),
    ]
