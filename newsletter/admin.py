from django.contrib import admin
from .models import Subscriber, Newsletter


@admin.register(Subscriber)
class SubscriberAdmin(admin.ModelAdmin):
    list_display = ("email", "subscribed_at")
    search_fields = ("email",)


@admin.register(Newsletter)
class NewsletterAdmin(admin.ModelAdmin):
    list_display = ("title", "created_at", "sent")
    list_filter = ("sent", "created_at")
    search_fields = ("title", "content")
    actions = ["send_selected_newsletters"]

    def send_selected_newsletters(self, request, queryset):
        total_sent = 0
        for newsletter in queryset:
            total_sent += newsletter.send_newsletter()
        self.message_user(request, f"Successfully sent newsletters to {total_sent} subscribers.")

    send_selected_newsletters.short_description = "Send selected newsletters to all subscribers"
