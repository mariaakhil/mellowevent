from django.db import models


class GalleryCategory(models.Model):
    """A filter button on the gallery page."""
    name = models.CharField(max_length=60)
    slug = models.SlugField(unique=True)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["order", "id"]
        verbose_name_plural = "gallery categories"

    def __str__(self):
        return self.name


class GallerySection(models.Model):
    """Headings of the gallery section on the home page and of the gallery page. Only the first record is used."""
    home_label = models.CharField("home: small heading", max_length=60, default="Gallery")
    home_heading = models.CharField("home: heading", max_length=80, default="Moments")
    home_heading_em = models.CharField("home: heading (highlighted part)", max_length=80, default="we've brought to life")
    home_intro = models.CharField("home: intro", max_length=250)
    home_button = models.CharField("home: button text", max_length=40, default="View Full Gallery")
    page_label = models.CharField("gallery page: small heading", max_length=60, default="Our gallery")
    page_heading = models.CharField("gallery page: heading", max_length=80, default="Moments")
    page_heading_em = models.CharField("gallery page: heading (highlighted part)", max_length=80,
                                       default="we've brought to life")
    page_intro = models.TextField("gallery page: intro")
    closing_line = models.CharField("gallery page: closing line", max_length=250)
    closing_button = models.CharField("gallery page: closing button text", max_length=40, default="Create Yours With Us")

    class Meta:
        verbose_name = "gallery section text"
        verbose_name_plural = "gallery section text"

    def __str__(self):
        return "Gallery section text"


class GalleryPhoto(models.Model):
    image = models.ImageField(upload_to="gallery/")
    category = models.ForeignKey(GalleryCategory, related_name="photos", on_delete=models.PROTECT)
    alt_text = models.CharField(max_length=250, blank=True)
    caption = models.CharField("caption", max_length=80, blank=True, help_text="Shown under the photo in the gallery")
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    home_label = models.CharField("home page label", max_length=60, blank=True,
                                  help_text="Fill in to show this photo in the home page photo strip")
    home_order = models.PositiveIntegerField("home page order", null=True, blank=True)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self):
        return self.alt_text or self.image.name
