from django.db import models


class AboutPage(models.Model):
    """Texts and photos on the About Us page. Only the first record is used."""
    # banner
    banner_label = models.CharField("banner: small heading", max_length=60, default="Mellow Outlook Events")
    banner_heading = models.CharField("banner: heading", max_length=60, default="About")
    banner_heading_em = models.CharField("banner: heading (highlighted part)", max_length=60, default="us")
    # who we are
    photo_main = models.ImageField("who we are: large photo", upload_to="about/")
    photo_main_alt = models.CharField(max_length=250, blank=True)
    photo_small = models.ImageField("who we are: small photo", upload_to="about/")
    photo_small_alt = models.CharField(max_length=250, blank=True)
    seal_top = models.CharField("round badge: top line", max_length=12, default="EST.")
    seal_bottom = models.CharField("round badge: bottom line", max_length=12, default="2016")
    seal_ring = models.CharField("round badge: text around the ring", max_length=80,
                                 default="Designing Experiences \u2022 Creating Memories \u2022")
    who_label = models.CharField("who we are: small heading", max_length=60, default="Who we are")
    who_heading = models.CharField("who we are: heading", max_length=80, default="Designing Experiences")
    who_heading_em = models.CharField("who we are: heading (highlighted part)", max_length=80,
                                      default="that stay with you")
    statement = models.TextField("who we are: big statement")
    who_body = models.TextField("who we are: paragraphs", help_text="Separate paragraphs with a blank line")
    who_button = models.CharField("who we are: button text", max_length=40, default="Plan With Us")
    # vision and mission
    aim_label = models.CharField("vision & mission: small heading", max_length=60, default="What drives us")
    aim_heading = models.CharField("vision & mission: heading", max_length=60, default="Vision")
    aim_heading_em = models.CharField("vision & mission: heading (highlighted part)", max_length=60, default="& mission")
    vision_lead = models.TextField("vision: main sentence")
    vision_text = models.TextField("vision: supporting sentence", blank=True)
    mission_lead = models.TextField("mission: main sentence")
    mission_points = models.TextField("mission: bullet points", help_text="One per line", blank=True)
    # what sets us apart
    apart_label = models.CharField("what sets us apart: small heading", max_length=60, default="The Mellow difference")
    apart_heading = models.CharField("what sets us apart: heading", max_length=60, default="What")
    apart_heading_em = models.CharField("what sets us apart: heading (highlighted part)", max_length=60,
                                        default="sets us apart")

    class Meta:
        verbose_name = "about page"
        verbose_name_plural = "about page"

    def __str__(self):
        return "About page"

    def who_paragraphs(self):
        return [p.strip() for p in self.who_body.split("\n\n") if p.strip()]

    def mission_list(self):
        return [p.strip() for p in self.mission_points.splitlines() if p.strip()]


class AboutReason(models.Model):
    """A card in "What sets us apart" on the About page."""
    title = models.CharField(max_length=60)
    title_em = models.CharField("title (highlighted part)", max_length=60, blank=True)
    text = models.TextField()
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["order", "id"]
        verbose_name = "difference card"

    def __str__(self):
        return f"{self.title} {self.title_em}".strip()
