from django.db import models


class Service(models.Model):
    slug = models.SlugField(unique=True, help_text="Also used as the value in the contact form")
    nav_label = models.CharField("menu label", max_length=60)
    tile_text = models.CharField("home page card text", max_length=120, blank=True)
    menu_text = models.CharField("menu dropdown text", max_length=80, blank=True)
    title = models.CharField(max_length=60)
    title_em = models.CharField("title (highlighted part)", max_length=60, blank=True)
    subtitle = models.CharField(max_length=200, blank=True)
    body = models.TextField(help_text="Separate paragraphs with a blank line")
    provides = models.TextField("what we provide", help_text="One item per line", blank=True)
    tagline = models.CharField(max_length=250, blank=True)
    image = models.ImageField(upload_to="services/")
    alt_text = models.CharField(max_length=250, blank=True)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self):
        return self.nav_label

    def paragraphs(self):
        return [p.strip() for p in self.body.split("\n\n") if p.strip()]

    def provides_list(self):
        return [c.strip() for c in self.provides.splitlines() if c.strip()]
