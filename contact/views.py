from django.shortcuts import render, redirect
from django.contrib import messages
from .models import ContactMessage


# Create your views here.
def contact_page(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        phone = request.POST.get("phone")
        subject = request.POST.get("subject")
        message = request.POST.get("message")

        if name and email and subject and message:
            ContactMessage.objects.create(
                name=name,
                email=email,
                phone=phone,
                subject=subject,
                message=message,
            )
            messages.success(request, "Your message has been sent successfully!")
            return redirect("contact:contact_page")
        else:
            messages.error(request, "Please fill in all required fields.")

    return render(request, "contact/contact.html")