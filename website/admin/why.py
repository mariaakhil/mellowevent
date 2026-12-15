from django.contrib import admin
from unfold.admin import ModelAdmin

from ..models import WhyReason, WhySection


@admin.register(WhySection)
class WhySectionAdmin(ModelAdmin):
    def has_add_permission(self, request):
        return not WhySection.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False


@admin.register(WhyReason)
class WhyReasonAdmin(ModelAdmin):
    list_display = ("__str__", "order", "is_active")
    list_editable = ("order", "is_active")
