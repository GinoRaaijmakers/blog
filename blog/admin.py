from django.contrib import admin

from .models import Comment, Entry, Topic


# Register your models here.
@admin.register(Topic)
class TopicAdmin(admin.ModelAdmin):
    list_display = ["text", "date_added", "owner"]
    list_filter = ["date_added", "owner"]
    search_fields = ["text"]


@admin.register(Entry)
class EntryAdmin(admin.ModelAdmin):
    list_display = ["topic", "text_preview", "date_added", "author"]
    list_filter = ["date_added", "topic", "author"]
    search_fields = ["text", "topic__text"]

    def text_preview(self, obj):
        return f"{obj.text[:50]}..." if len(obj.text) > 50 else obj.text

    text_preview.short_description = "Text Preview"


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ["entry", "text_preview", "date_added", "author"]
    list_filter = ["date_added", "author"]
    search_fields = ["text", "entry__text"]

    def text_preview(self, obj):
        return f"{obj.text[:50]}..." if len(obj.text) > 50 else obj.text

    text_preview.short_description = "Text Preview"
