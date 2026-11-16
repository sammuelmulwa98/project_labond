from django.db import models
from django.conf import settings


def team_profile_picture_path(instance, filename):
    # Store images in media/team/user_<id>/<filename>
    return f"team/user_{instance.user.id}/{filename}"


class TeamMember(models.Model):
    ROLE_CHOICES = [
        ("manager", "Manager"),
        ("developer", "Developer"),
        ("designer", "Designer"),
        ("partner", "Partner"),
        ("marketing", "Marketing"),
        ("support", "Support"),
        ("sales person", "Sales Person"),
        ("social media admin", "Social Media Admin"),
        ("other", "Other"),
    ]

    # Link to User for username, email, etc.
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="team_profile"
    )
    full_name = models.CharField(max_length=200)
    profile_picture = models.ImageField(
        upload_to=team_profile_picture_path,
        default="profile_pics/default.png",
        blank=True,
        null=True
    )
    role = models.CharField(max_length=50, choices=ROLE_CHOICES, default="other")
    phone_number = models.CharField(max_length=20, blank=True, null=True)
    email = models.EmailField(blank=True, null=True)
    address = models.CharField(max_length=255, blank=True, null=True)
    bio = models.TextField(max_length=500, blank=True, null=True)

    class Meta:
        ordering = ["role", "full_name"]

    def __str__(self):
        return f"{self.full_name} ({self.role})"
