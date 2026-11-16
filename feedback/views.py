from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .forms import FeedbackForm
from .models import Feedback


# Create your views here.
def feedback_list(request):
    feedbacks = Feedback.objects.select_related("user").all()

    if request.method == "POST":
        if request.user.is_authenticated:
            form = FeedbackForm(request.POST)
            if form.is_valid():
                fb = form.save(commit=False)
                fb.user = request.user
                fb.save()
                messages.success(request, "Your Feedback has been submitted.")
                return redirect("feedback:feedback_list")
        else:
            messages.error(request, "You must be logged in to leave feedback.")
            return redirect("accounts:login")
    else:
        form = FeedbackForm()

    return render(request, "feedback/feedback_list.html", {
        "form": form,
        "feedbacks": feedbacks,
    })

