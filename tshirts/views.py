from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required

from .models import AvailableDesign
from .forms import AvailableDesignOrderForm, CustomDesignOrderForm

from notifications.models import Notification
from django.core.mail import mail_admins
from django.contrib.auth.models import User


@login_required
def tshirts_view(request):
    available_designs = AvailableDesign.objects.all()

    available_form = AvailableDesignOrderForm()
    custom_form = CustomDesignOrderForm()

    if request.method == "POST":
        if "available_order" in request.POST:  # From Available Designs tab
            form = AvailableDesignOrderForm(request.POST)
            if form.is_valid():
                order = form.save(commit=False)
                order.user = request.user

                # Link the selected design
                design_id = request.POST.get("design_id")
                if design_id:
                    order.design = available_designs.get(pk=design_id)

                order.save()

                # send notification
                Notification.objects.create(
                    user=request.user,
                    message=f"Hello @{request.user.username}, Your order has been placed successfully."
                            f"Our La'Bond team is working on it and will contact you shortly."
                )

                messages.success(request, "Your order for a La’Bond design t-shirt has been placed!")

                # send email to admins
                mail_admins(
                    subject="New T-shirt Order Placed",
                    message=f"A new order has been placed by @{request.user.username}."
                            f"Check the admin dashboard for details.",
                    fail_silently=False,
                )

                # notification for all staff/admin users
                admins = User.objects.filter(is_staff=True)
                for admin in admins:
                    Notification.objects.create(
                        user=admin,
                        message=f"New T-shirt order placed by @{request.user.username}.",
                    )

                return redirect("tshirts:tshirts")
            else:
                messages.error(request, "Please correct the errors in the Available Design form.")

        elif "custom_order" in request.POST:  # From Custom Designs tab
            custom_form = CustomDesignOrderForm(request.POST, request.FILES)
            if custom_form.is_valid():
                order = custom_form.save(commit=False)
                order.user = request.user
                order.save()

                # send notification
                Notification.objects.create(
                    user=request.user,
                    message=f"Hello @{request.user.username}, Your custom T-shirt order has been placed! Our team will contact you shortly."
                )

                messages.success(request, "Your custom T-shirt order has been placed!")
                return redirect("tshirts:tshirts")
            else:
                messages.error(request, "Please correct the errors in the Custom Design form.")

    else:
        available_form = AvailableDesignOrderForm()
        custom_form = CustomDesignOrderForm()

    # ✅ Always return render, even if POST and invalid
    return render(
        request,
        "tshirts/tshirts.html",
        {
            "available_designs": available_designs,
            "available_form": available_form,
            "custom_form": custom_form,
        },
    )
