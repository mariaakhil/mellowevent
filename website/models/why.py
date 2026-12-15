from django.db import models


class WhySection(models.Model):
    """Heading and intro of the "Why choose us" section on the home page. Only the first record is used."""
    label = models.CharField("small heading", max_length=60, default="Why choose us")
    heading = models.CharField(max_length=80, default="Why")
    heading_em = models.CharField("heading (highlighted part)", max_length=80, default="Mellow Outlook Events?")
    intro = models.TextField()
    button_text = models.CharField(max_length=40, default="Know Us Better")
    button_link = models.CharField(max_length=200, default="/about/")

    class Meta:
        verbose_name = "why choose us section"
        verbose_name_plural = "why choose us section"

    def __str__(self):
        return f"{self.heading} {self.heading_em}"


class WhyReason(models.Model):
    """A card in the "Why choose us" section."""
    title = models.CharField(max_length=60)
    title_em = models.CharField("title (highlighted part)", max_length=60, blank=True)
    text = models.TextField()
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["order", "id"]
        verbose_name = "reason"

    def __str__(self):
        return f"{self.title} {self.title_em}".strip()
