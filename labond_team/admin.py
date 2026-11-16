from django.contrib import admin
from .models import TeamMember


@admin.register(TeamMember)
class TeamMemberAdmin(admin.ModelAdmin):
    list_display = ("full_name", "role", "user", "email", "phone_number")
    list_filter = ("role",)
    search_fields = ("full_name", "user__username", "email", "phone_number")
    ordering = ("role", "full_name")

    fieldsets = (
        ("User Link", {
            "fields": ("user",)
        }),
        ("Personal Info", {
            "fields": ("full_name", "profile_picture", "role", "bio")
        }),
        ("Contact Info", {
            "fields": ("email", "phone_number", "address")
        }),
    )
