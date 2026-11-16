from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import CustomUserCreationForm, UserUpdateForm, ProfileUpdateForm


# Create your views here.
def login_view(request):
    return redirect("core:homepage")


def register_view(request):
    if request.method == "POST":
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            messages.success(request, "Your account has been created successfully!")
            login(request, user)  # log in the user immediately

            return redirect("core:homepage")
    else:
        form = CustomUserCreationForm()
    return render(request, "accounts/register.html", {"form": form})


@login_required
def profile_view(request):
    if request.method == "POST":
        user_form = UserUpdateForm(request.POST, instance=request.user)
        profile_form = ProfileUpdateForm(
            request.POST, request.FILES, instance=request.user.profile
        )

        # Attach full name manually
        user_form.data = user_form.data.copy()
        user_form.data["full_name"] = request.POST.get("full_name", "")

        if user_form.is_valid() and profile_form.is_valid():
            user_form.save()
            profile_form.save()
            messages.success(request, "Your profile has been updated successfully.")
            return redirect("accounts:profile")
        else:
            messages.error(request, "Profile update unsuccessful! Please correct the errors.")

    else:
        full_name = f"{request.user.first_name} {request.user.last_name}".strip()
        user_form = UserUpdateForm(
            instance=request.user, initial={"full_name": full_name}
        )
        profile_form = ProfileUpdateForm(instance=request.user.profile)

    return render(
        request,
        "accounts/profile.html",
        {
            "user_form": user_form,
            "profile_form": profile_form,
        },
    )
