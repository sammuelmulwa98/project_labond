from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from accounts.models import UserProfile


class Command(BaseCommand):
    help = "Backfill missing UserProfile objects and profile pictures with default image"

    def handle(self, *args, **kwargs):
        default_pic = "profile_pics/default.jpg"

        for user in User.objects.all():
            profile, created = UserProfile.objects.get_or_create(user=user)

            # If profile picture is missing, assign default
            if not profile.profile_picture:
                profile.profile_picture = default_pic
                profile.save()
                self.stdout.write(self.style.SUCCESS(
                    f"✅ Set default picture for {user.username}"
                ))
            else:
                self.stdout.write(self.style.WARNING(
                    f"➡️ {user.username} already has a profile picture"
                ))

        self.stdout.write(self.style.SUCCESS("🎉 Backfill complete!"))
