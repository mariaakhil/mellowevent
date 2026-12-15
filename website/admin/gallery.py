from django.contrib import admin
from unfold.admin import ModelAdmin

from ..models import GalleryCategory, GalleryPhoto, GallerySection


@admin.register(GalleryPhoto)
class GalleryPhotoAdmin(ModelAdmin):
    list_display = ("__str__", "category", "caption", "order", "is_active", "home_order")
    list_editable = ("order", "is_active")
    list_filter = ("category", "is_active")
    search_fields = ("alt_text", "caption")


@admin.register(GalleryCategory)
class GalleryCategoryAdmin(ModelAdmin):
    list_display = ("name", "slug", "order", "is_active")
    list_editable = ("order", "is_active")
    prepopulated_fields = {"slug": ("name",)}


@admin.register(GallerySection)
class GallerySectionAdmin(ModelAdmin):
    def has_add_permission(self, request):
        return not GallerySection.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False
