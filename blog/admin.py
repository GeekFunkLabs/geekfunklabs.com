from django.contrib import admin
from django.utils.html import format_html

from .models import BlogPost, Tag, BlogImage


admin.site.register(Tag)


@admin.register(BlogPost)
class BlogPostAdmin(admin.ModelAdmin):
    list_display = ("title", "created", "updated")
    list_filter = ("created", "updated", "published", "tags")
    search_fields = ("title", "body_md")
    prepopulated_fields = {"slug": ("title",)}


@admin.register(BlogImage)
class BlogImageAdmin(admin.ModelAdmin):
    list_display = ("name", "thumbnail", "markdown_snippet")
    readonly_fields = ("markdown_snippet", "preview")
    search_fields = ("name", "caption")
    prepopulated_fields = {"slug": ("name",)}

    def thumbnail(self, obj):
        if obj.image:
            return format_html(
                '<a href="{0}">'
                '<img src="{0}" style="max-height: 100px; max-width: 150px;" />'
                '</a>',
                obj.image.url,
            )
        return "-"

    def preview(self, obj):
        if obj.image:
            return format_html(
                '<a href="{0}">'
                '<img src="{0}" style="max-height: 400px; max-width: 600px;" />'
                '</a>',
                obj.image.url,
            )
        return "-"

    def markdown_snippet(self, obj):
        if obj.image:
            return format_html(
                "<code>![{}]({})</code>",
                obj.name,
                obj.image.url,
            )
        return "-"

