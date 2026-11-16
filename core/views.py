from django.shortcuts import render
from django.http import HttpResponse
from services.models import Service


# Create your views here.
def homepage(request):
    services = Service.objects.all()[:6]  # fetch latest 6 services
    return render(request, "core/homepage.html", {"services": services})


def about(request):
    return render(request, "core/about.html")
