from django.db import models


class HeroSection(models.Model):
    """Home page hero text. Only one record is used (the first)."""
    kicker = models.CharField(max_length=120, default="Experience designers \u00b7 South India")
    headline_thin = models.CharField("headline line 1", max_length=60, default="Where Ideas")
    headline_gold = models.CharField("headline line 2", max_length=60, default="Become")
    headline_slab = models.CharField("headline line 3", max_length=60, default="Experiences")
    lead = models.TextField("intro paragraph")
    primary_text = models.CharField("main button text", max_length=40, default="Start a Conversation")
    primary_link = models.CharField("main button link", max_length=200, default="/contact/")
    secondary_text = models.CharField("second button text", max_length=40, default="Explore Services")
    secondary_link = models.CharField("second button link", max_length=200, default="#services")

    class Meta:
        verbose_name = "hero section"
        verbose_name_plural = "hero section"

    def __str__(self):
        return f"{self.headline_thin} {self.headline_gold} {self.headline_slab}"


class HeroSlide(models.Model):
    """A slide in the home page hero slideshow."""
    title = models.CharField(max_length=80)
    caption = models.CharField(max_length=160, blank=True)
    tab_label = models.CharField("tab label", max_length=30, help_text="Short name on the slide tab")
    image = models.ImageField(upload_to="hero/")
    alt_text = models.CharField(max_length=200, blank=True)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self):
        return self.title


class HeroStat(models.Model):
    """A figure in the strip under the hero (e.g. 1,000+ Experiences delivered)."""
    value = models.CharField(max_length=40, help_text='Text shown, e.g. "1,000+" or "10+ Years"')
    count_to = models.PositiveIntegerField("count up to", null=True, blank=True,
                                           help_text="Optional: number the figure counts up to (shows with a +)")
    label = models.CharField(max_length=80)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self):
        return f"{self.value} {self.label}"


class HeroTickerItem(models.Model):
    """A word/phrase in the scrolling ribbon at the bottom of the hero."""
    text = models.CharField(max_length=60)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["order", "id"]
        verbose_name = "ribbon item"

    def __str__(self):
        return self.text
