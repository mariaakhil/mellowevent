from django.contrib import admin
from unfold.admin import ModelAdmin, TabularInline

from ..models import ApproachPoint, Project, ProjectPhoto, WorkSection


class ProjectPhotoInline(TabularInline):
    model = ProjectPhoto
    extra = 1


@admin.register(Project)
class ProjectAdmin(ModelAdmin):
    list_display = ("client", "label", "order", "is_active")
    list_editable = ("order", "is_active")
    prepopulated_fields = {"slug": ("client",)}
    inlines = [ProjectPhotoInline]


@admin.register(WorkSection)
class WorkSectionAdmin(ModelAdmin):
    def has_add_permission(self, request):
        return not WorkSection.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False


@admin.register(ApproachPoint)
class ApproachPointAdmin(ModelAdmin):
    list_display = ("title", "order", "is_active")
    list_editable = ("order", "is_active")
