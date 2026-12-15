from django.contrib import admin
from django.urls import reverse_lazy

from ..models import BlogPost, Enquiry, GalleryPhoto, Project, Service


def dashboard_callback(request, context):
    def card(title, value, url, icon, hot=False):
        return {"title": title, "value": value, "url": url, "icon": icon, "hot": hot}

    context["cards"] = [
        card("New enquiries", Enquiry.objects.filter(is_read=False).count(),
             reverse_lazy("admin:website_enquiry_changelist") + "?is_read__exact=0", "mark_email_unread", True),
        card("Total enquiries", Enquiry.objects.count(), reverse_lazy("admin:website_enquiry_changelist"), "mail"),
        card("Work stories", Project.objects.count(), reverse_lazy("admin:website_project_changelist"), "work"),
        card("Gallery photos", GalleryPhoto.objects.count(), reverse_lazy("admin:website_galleryphoto_changelist"), "photo_library"),
        card("Services", Service.objects.count(), reverse_lazy("admin:website_service_changelist"), "celebration"),
        card("Blog posts", BlogPost.objects.count(), reverse_lazy("admin:website_blogpost_changelist"), "article"),
    ]
    context["recent_enquiries"] = Enquiry.objects.all()[:6]
    context["quick_actions"] = [
        ("Edit hero text", reverse_lazy("admin:website_herosection_changelist")),
        ("Hero slides", reverse_lazy("admin:website_heroslide_changelist")),
        ("Add gallery photo", reverse_lazy("admin:website_galleryphoto_add")),
        ("Add work story", reverse_lazy("admin:website_project_add")),
        ("Write blog post", reverse_lazy("admin:website_blogpost_add")),
    ]
    return context


admin.site.site_url = "/"
