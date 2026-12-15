from django.db import models


class Enquiry(models.Model):
    """A message sent through the contact form."""
    name = models.CharField(max_length=120)
    phone = models.CharField(max_length=30)
    email = models.EmailField(blank=True)
    service = models.CharField("type of event", max_length=80)
    event_date = models.DateField(null=True, blank=True)
    message = models.TextField()
    created_at = models.DateTimeField("received", auto_now_add=True)
    is_read = models.BooleanField("read", default=False)

    class Meta:
        ordering = ["-created_at"]
        verbose_name_plural = "enquiries"

    def __str__(self):
        return f"{self.name} - {self.service}"
