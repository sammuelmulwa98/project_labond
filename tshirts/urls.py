from django.urls import path
from . import views

app_name = "tshirts"

urlpatterns = [
    path("", views.tshirts_view, name="tshirts"),  # /tshirts/
]
