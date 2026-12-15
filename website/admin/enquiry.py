from django.contrib import admin, messages
from unfold.admin import ModelAdmin
from unfold.decorators import action, display

from ..models import Enquiry


@admin.register(Enquiry)
class EnquiryAdmin(ModelAdmin):
    list_display = ("name", "phone", "email", "service", "event_date", "created_at", "status")
    list_filter = ("is_read", "service", "created_at")
    search_fields = ("name", "phone", "email", "message")
    readonly_fields = ("name", "phone", "email", "service", "event_date", "message", "created_at")
    fields = ("name", "phone", "email", "service", "event_date", "message", "created_at", "is_read")
    actions = ["mark_read", "mark_unread"]

    @display(description="Status", label={"New": "warning", "Read": "success"})
    def status(self, obj):
        return "Read" if obj.is_read else "New"

    def has_add_permission(self, request):
        return False

    @action(description="Mark selected as read")
    def mark_read(self, request, queryset):
        n = queryset.update(is_read=True)
        self.message_user(request, f"{n} enquiries marked as read.", messages.SUCCESS)

    @action(description="Mark selected as new")
    def mark_unread(self, request, queryset):
        n = queryset.update(is_read=False)
        self.message_user(request, f"{n} enquiries marked as new.", messages.SUCCESS)
