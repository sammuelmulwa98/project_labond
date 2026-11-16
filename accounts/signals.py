from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth.models import User
from .models import UserProfile
from notifications.models import Notification


@receiver(post_save, sender=User)
def create_or_update_user_profile(sender, instance, created, **kwargs):
    if created:
        # Create a new profile with default picture
        UserProfile.objects.create(
            user=instance,
            profile_picture="profile_pics/default.jpg"
        )

        # send welcome notification
        Notification.objects.create(
            user=instance,
            message="🎉 Welcome to the La’Bond family! We’re excited to have you with us."
        )

    else:
        instance.profile.save()  # update profile if user already exists
