from django.contrib import admin
from unfold.admin import ModelAdmin, TabularInline

from ..models import BlogPost


@admin.register(BlogPost)
class BlogPostAdmin(ModelAdmin):
    list_display = ("title", "category", "order", "is_published")
    list_editable = ("order", "is_published")
    prepopulated_fields = {"slug": ("title",)}
