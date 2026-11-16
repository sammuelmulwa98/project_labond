from django.db import models
from django.utils import timezone
from django.core.mail import send_mail
from django.conf import settings


class Subscriber(models.Model):
    email = models.EmailField(unique=True)
    subscribed_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return self.email


class Newsletter(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    created_at = models.DateTimeField(default=timezone.now)
    sent = models.BooleanField(default=False)

    def __str__(self):
        return self.title

    def send_newsletter(self):
        """Send this newsletter to all subscribers"""
        from .models import Subscriber
        subscribers = Subscriber.objects.all().values_list("email", flat=True)

        if not subscribers:
            return 0

        send_mail(
            subject=self.title,
            message=self.content,
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=list(subscribers),
            fail_silently=False,
        )
        self.sent = True
        self.save(update_fields=["sent"])
        return len(subscribers)
