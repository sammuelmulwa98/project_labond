from django.contrib import admin
from .models import AvailableDesign, AvailableDesignOrder, CustomDesignOrder


@admin.register(AvailableDesign)
class AvailableDesignAdmin(admin.ModelAdmin):
    list_display = ("title", "uploaded_at")
    search_fields = ("title",)
    ordering = ("-uploaded_at",)


@admin.register(AvailableDesignOrder)
class AvailableDesignOrderAdmin(admin.ModelAdmin):
    list_display = ("user", "design", "size", "color", "address", "status", "placed_at")
    list_filter = ("status", "size", "color", "placed_at")
    search_fields = ("user__username", "design__title", "address")
    ordering = ("-placed_at",)


@admin.register(CustomDesignOrder)
class CustomDesignOrderAdmin(admin.ModelAdmin):
    list_display = ("user", "size", "color", "address", "status", "placed_at")
    list_filter = ("status", "size", "color", "placed_at")
    search_fields = ("user__username", "address", "description")
    ordering = ("-placed_at",)
