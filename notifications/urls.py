from django.urls import path
from . import views

app_name = "notifications"

urlpatterns = [
    path('', views.notifications_list, name="notification_list"),
    path('mark/<int:pk>/<str:action>/', views.mark_notification, name="mark_notification"),
    path('mark-all-as-read/', views.mark_all_as_read, name="mark_all_as_read"),
    path('dismiss/<int:pk>/', views.dismiss_general_notification, name="dismiss_general"),
]
