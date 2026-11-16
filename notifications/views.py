from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Notification


# Create your views here.
@login_required
def notifications_list(request):
    # User-specific
    user_notifications = []
    if request.user.is_authenticated:
        user_notifications = request.user.notifications.all()

    # General
    general_notifications = Notification.objects.filter(user__isnull=True)

    context = {
        "user_notifications": user_notifications,
        "general_notifications": general_notifications,
    }

    return render(request, "notifications/notification_list.html", context)


@login_required
def mark_notification(request, pk, action):
    notification = get_object_or_404(Notification, pk=pk, user=request.user)
    if action == "read":
        notification.mark_as_read()
    elif action == "unread":
        notification.mark_as_unread()
    return redirect("notifications:notification_list")


@login_required
def mark_all_as_read(request):
    request.user.notifications.filter(is_read=False).update(is_read=True)
    return redirect("notifications:notification_list")


@login_required
def dismiss_general_notification(request, pk):
    notification = get_object_or_404(Notification, pk=pk, user__isnull=True)
    notification.dismissed_by.add(request.user)
    return redirect("notifications:notification_list")
