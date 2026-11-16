# notifications/templatetags/notification_tag.py
from django import template

register = template.Library()


@register.simple_tag
def unread_notifications(user):
    """ Returns the number of unread notifications for the given user """
    if user.is_authenticated:
        return user.notifications.filter(is_read=False).count()
    return 0


@register.filter
def is_dismissed_for(note, user):
    if user.is_authenticated:
        return note.is_dismissed_for(user)
    return False
