from django.db import models


class ContactSection(models.Model):
    """Texts on the contact page. Only the first record is used."""
    banner_label = models.CharField("banner: small heading", max_length=60, default="Contact us")
    banner_heading = models.CharField("banner: heading", max_length=80, default="Let's start")
    banner_heading_em = models.CharField("banner: heading (highlighted part)", max_length=80, default="a conversation")
    banner_text = models.CharField("banner: line under heading", max_length=250)
    label = models.CharField("left side: small heading", max_length=80, default="We'd love to hear from you")
    heading = models.CharField("left side: heading", max_length=120, default="Designing experiences.")
    heading_em = models.CharField("left side: heading (highlighted part)", max_length=120,
                                  default="Creating memories. Inspiring connections.")
    body = models.TextField("left side: paragraphs", help_text="Separate paragraphs with a blank line")
    area_line = models.CharField("service area line", max_length=120, default="Serving clients across South India")
    form_title = models.CharField(max_length=80, default="Tell us about your event")
    success_message = models.CharField(
        max_length=200, default="Thank you! Your enquiry has been received. We will be in touch shortly.")

    class Meta:
        verbose_name = "contact page text"
        verbose_name_plural = "contact page text"

    def __str__(self):
        return "Contact page text"

    def paragraphs(self):
        return [p.strip() for p in self.body.split("\n\n") if p.strip()]
