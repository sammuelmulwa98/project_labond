from django.urls import path
from . import views

app_name = "labond_team"

urlpatterns = [
    path("", views.team_list, name="list"),
]
