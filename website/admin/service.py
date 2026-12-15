from django.contrib import admin
from unfold.admin import ModelAdmin, TabularInline

from ..models import Service


@admin.register(Service)
class ServiceAdmin(ModelAdmin):
    list_display = ("nav_label", "tile_text", "order", "is_active")
    list_editable = ("order", "is_active")
    prepopulated_fields = {"slug": ("nav_label",)}
