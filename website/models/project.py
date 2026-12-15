from django.db import models


class Project(models.Model):
    """A client story on the Our work page."""
    slug = models.SlugField(unique=True)
    client = models.CharField(max_length=80)
    label = models.CharField("event type", max_length=100)
    figure = models.CharField("key facts line", max_length=120, blank=True)
    heading = models.CharField(max_length=200)
    body = models.TextField(help_text="Separate paragraphs with a blank line")
    closing = models.CharField("closing line", max_length=250, blank=True)
    contributions = models.TextField("our contribution", help_text="One item per line", blank=True)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self):
        return self.client

    def paragraphs(self):
        return [p.strip() for p in self.body.split("\n\n") if p.strip()]

    @property
    def cover(self):
        first = self.photos.first()
        return first.image if first else None

    def contribution_list(self):
        return [c.strip() for c in self.contributions.splitlines() if c.strip()]


class ProjectPhoto(models.Model):
    project = models.ForeignKey(Project, related_name="photos", on_delete=models.CASCADE)
    image = models.ImageField(upload_to="projects/")
    alt_text = models.CharField(max_length=250, blank=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "id"]


class WorkSection(models.Model):
    """Headings and texts around the work stories (home page and Our work page). Only the first record is used."""
    home_label = models.CharField("home: small heading", max_length=60, default="Our work")
    home_heading = models.CharField("home: heading", max_length=80, default="Every experience")
    home_heading_em = models.CharField("home: heading (highlighted part)", max_length=80, default="has a story")
    home_button = models.CharField("home: button text", max_length=40, default="View Our Work")
    page_label = models.CharField("work page: small heading", max_length=60, default="Our work")
    page_heading = models.CharField("work page: heading", max_length=80, default="Every experience")
    page_heading_em = models.CharField("work page: heading (highlighted part)", max_length=80, default="has a story")
    page_intro = models.TextField("work page: intro")
    approach_label = models.CharField("approach: small heading", max_length=60, default="Our approach")
    approach_heading = models.CharField("approach: heading", max_length=120, default="Every experience begins with")
    approach_heading_em = models.CharField("approach: heading (highlighted part)", max_length=120,
                                           default="understanding your vision")
    cta_heading = models.CharField("closing: heading", max_length=80, default="Let's create your")
    cta_heading_em = models.CharField("closing: heading (highlighted part)", max_length=80, default="next success story")
    cta_text = models.TextField("closing: paragraphs", help_text="Separate paragraphs with a blank line")
    cta_highlight = models.CharField("closing: bold line", max_length=150, blank=True)
    cta_button = models.CharField("closing: button text", max_length=40, default="Start a Conversation")

    class Meta:
        verbose_name = "work section text"
        verbose_name_plural = "work section text"

    def __str__(self):
        return "Work section text"

    def cta_paragraphs(self):
        return [p.strip() for p in self.cta_text.split("\n\n") if p.strip()]


class ApproachPoint(models.Model):
    """One point in the "Our approach" block on the work page."""
    title = models.CharField(max_length=60)
    text = models.TextField()
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["order", "id"]
        verbose_name = "approach point"

    def __str__(self):
        return self.title
