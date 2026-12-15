from unfold.admin import ModelAdmin
from django.contrib import admin

from ..models import ContactSection


@admin.register(ContactSection)
class ContactSectionAdmin(ModelAdmin):
    def has_add_permission(self, request):
        return not ContactSection.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False
