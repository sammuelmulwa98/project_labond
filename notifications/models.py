from django.db import models
from django.conf import settings
from django.contrib.auth.models import User


# Create your models here.


class Notification(models.Model):
    """
        A model that supports both user-specific and general notifications.
        - If `user` is set → user-specific notification.
        - If `user` is NULL → general notification for all users.
    """
    #  If user is null --> it's a general notification
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="notifications",
        blank=True,
        null=True,
        help_text="Target user for personal notifications. Leave empty for general notifications."
    )

    message = models.TextField()  # allows longer messages
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    # for general notifications
    dismissed_by = models.ManyToManyField(
        settings.AUTH_USER_MODEL,
        blank=True,
        related_name="dismissed_notifications",
        help_text="Users who dismissed this general notifications."
    )

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        if self.user:
            return f"To {self.user.username}: {self.message[:40]}"
        return f"General: {self.message[:40]}."

    # ===  Utility methods  ===

    def is_dismissed_for(self, user):
        """Check if a general notification was dismissed by a user."""
        if self.user:  # personal notification → not dismissible
            return False
        return self.dismissed_by.filter(pk=user.pk).exists()

    def mark_as_read(self):
        """Mark this notification as read."""
        if not self.is_read:
            self.is_read = True
            self.save(update_fields=["is_read"])

    def mark_as_unread(self):
        """Mark this notification as unread."""
        if self.is_read:
            self.is_read = False
            self.save(update_fields=["is_read"])
