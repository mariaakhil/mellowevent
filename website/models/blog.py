from django.db import models


class BlogPost(models.Model):
    slug = models.SlugField(unique=True)
    title = models.CharField(max_length=250)
    short_title = models.CharField(max_length=120, blank=True, help_text="Used in the Read next box")
    category = models.CharField(max_length=60)
    read_minutes = models.PositiveIntegerField(default=1)
    excerpt = models.TextField()
    image = models.ImageField("list image", upload_to="blog/")
    hero_image = models.ImageField("article image", upload_to="blog/", blank=True)
    hero_alt = models.CharField(max_length=250, blank=True)
    body = models.TextField(help_text="Article HTML (h2, p, ul tags)")
    order = models.PositiveIntegerField(default=0)
    is_published = models.BooleanField(default=True)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self):
        return self.title
