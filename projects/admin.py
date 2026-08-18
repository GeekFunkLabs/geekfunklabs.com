from django.contrib import admin
from .models import Project, ProjectImage


class ProjectImageInline(admin.TabularInline):
    model = ProjectImage
    extra = 3


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    prepopulated_fields = {"slug": ("name",)}
    inlines = [ProjectImageInline]
    list_display = ("name", "status")
    fieldsets = (
        (None, {
            "fields": (
                "name",
                "slug",
                "summary",
                "status",
                "cover_image",
                "description_md",
                "last_updated",
            ),
        }),
        ("Links", {
            "fields": (
                "discussion_url",
                "docs_url",
                "source_url",
                "store_url",
                "issue_url",
            ),
        })
    )

