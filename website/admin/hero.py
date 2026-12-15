from django.contrib import admin
from unfold.admin import ModelAdmin, TabularInline

from ..models import HeroSection, HeroSlide, HeroStat, HeroTickerItem


@admin.register(HeroSection)
class HeroSectionAdmin(ModelAdmin):
    def has_add_permission(self, request):
        return not HeroSection.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False


@admin.register(HeroSlide)
class HeroSlideAdmin(ModelAdmin):
    list_display = ("title", "tab_label", "order", "is_active")
    list_editable = ("order", "is_active")


@admin.register(HeroStat)
class HeroStatAdmin(ModelAdmin):
    list_display = ("value", "label", "count_to", "order", "is_active")
    list_editable = ("order", "is_active")


@admin.register(HeroTickerItem)
class HeroTickerItemAdmin(ModelAdmin):
    list_display = ("text", "order", "is_active")
    list_editable = ("order", "is_active")
