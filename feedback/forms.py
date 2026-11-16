from django import forms
from .models import Feedback


class FeedbackForm(forms.ModelForm):
    class Meta:
        model = Feedback
        fields = ["rating", "comment"]

        widgets = {
            "rating": forms.NumberInput(
                attrs={"type": "range", "min": "1","max": "5", "class": "w-full"}
            ),
            "comment": forms.Textarea(
                attrs={"rows": 3, "placeholder": "Write your review...", "class": "border-2 border-gray-400 text-center"}
            ),
        }
