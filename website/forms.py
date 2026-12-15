from django import forms

from .models import Enquiry, Service


def event_type_options():
    """(slug, label) pairs for the contact form: every active service plus 'Something else'."""
    options = [(s.slug, s.nav_label) for s in Service.objects.filter(is_active=True)]
    options.append(("other", "Something else"))
    return options


class EnquiryForm(forms.ModelForm):
    class Meta:
        model = Enquiry
        fields = ["name", "phone", "email", "service", "event_date", "message"]

    def clean_service(self):
        slug = self.cleaned_data["service"]
        labels = dict(event_type_options())
        if slug not in labels:
            raise forms.ValidationError("Please choose a type of event.")
        return labels[slug]
