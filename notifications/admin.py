from django.contrib import admin
from .models import Notification


@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):
    list_display = ("message_preview", "user", "is_read", "created_at", "is_general")
    list_filter = ("is_read", "created_at")
    search_fields = ("message", "user__username")
    date_hierarchy = "created_at"
    ordering = ("-created_at",)

    def message_preview(self, obj):
        return (obj.message[:50] + "…") if len(obj.message) > 50 else obj.message
    message_preview.short_description = "Message"

    def is_general(self, obj):
        return obj.user is None
    is_general.boolean = True
    is_general.short_description = "General?"

    fieldsets = (
        (None, {
            "fields": ("message", "user", "is_read")
        }),
        ("General Notification", {
            "fields": ("dismissed_by",),
            "description": "Leave 'user' empty for general notifications."
        }),
        ("Timestamps", {
            "fields": ("created_at",),
        }),
    )
    readonly_fields = ("created_at",)
