from django.contrib import admin
from unfold.admin import ModelAdmin

from ..models import AboutPage, AboutReason


@admin.register(AboutPage)
class AboutPageAdmin(ModelAdmin):
    fieldsets = (
        ("Banner", {"fields": ("banner_label", "banner_heading", "banner_heading_em")}),
        ("Who we are", {"fields": ("who_label", "who_heading", "who_heading_em", "statement", "who_body", "who_button",
                                   "photo_main", "photo_main_alt", "photo_small", "photo_small_alt",
                                   "seal_top", "seal_bottom", "seal_ring")}),
        ("Vision & mission", {"fields": ("aim_label", "aim_heading", "aim_heading_em", "vision_lead", "vision_text",
                                         "mission_lead", "mission_points")}),
        ("What sets us apart (heading)", {"fields": ("apart_label", "apart_heading", "apart_heading_em")}),
    )

    def has_add_permission(self, request):
        return not AboutPage.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False


@admin.register(AboutReason)
class AboutReasonAdmin(ModelAdmin):
    list_display = ("__str__", "order", "is_active")
    list_editable = ("order", "is_active")
