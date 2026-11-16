from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Subscriber


def subscribe(request):
    if request.method == "POST":
        email = request.POST.get("email")
        if email:
            subscriber, created = Subscriber.objects.get_or_create(email=email)
            if created:
                messages.success(request, "Thanks for subscribing!")
            else:
                messages.info(request, "You are already subscribed.")
        return redirect(request.META.get("HTTP_REFERER", "/"))
