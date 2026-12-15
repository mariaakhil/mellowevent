import django.db.models.deletion
from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [("website", "0015_seed_gallery_sections")]

    operations = [
        migrations.RemoveField(model_name="galleryphoto", name="category"),
        migrations.RenameField(model_name="galleryphoto", old_name="category_fk", new_name="category"),
        migrations.AlterField(
            model_name="galleryphoto",
            name="category",
            field=models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, related_name="photos", to="website.gallerycategory"),
        ),
    ]
