from django.contrib import admin
from .models import Feedback


# Register your models here.


@admin.register(Feedback)
class FeedbackAdmin(admin.ModelAdmin):
    list_display = ("rating", "created_at")
    search_fields = ("comment",)
    list_filter = ("rating", "created_at")
