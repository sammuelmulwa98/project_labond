from django import forms
from .models import AvailableDesignOrder, CustomDesignOrder


class AvailableDesignOrderForm(forms.ModelForm):
    class Meta:
        model = AvailableDesignOrder
        fields = ["design", "text_on_tshirt", "color", "size", "address"]
        widgets = {
            "design": forms.HiddenInput(),  # user picks design via carousel
            "text_on_tshirt": forms.TextInput(attrs={
                "placeholder": "Optional text on T-shirt",
                "class": "w-full px-3 py-2 rounded border border-gray-300 focus:ring-2 focus:ring-blue-500 focus:outline-none"
            }),
            "color": forms.Select(attrs={
                "class": "w-full px-3 py-2 rounded border border-gray-300 bg-white focus:ring-2 focus:ring-blue-500 focus:outline-none"
            }),
            "size": forms.Select(attrs={
                "class": "w-full px-3 py-2 rounded border border-gray-300 bg-white focus:ring-2 focus:ring-blue-500 focus:outline-none"
            }),
            "address": forms.TextInput(attrs={
                "placeholder": "Delivery address",
                "class": "w-full px-3 py-2 rounded border border-gray-300 focus:ring-2 focus:ring-blue-500 focus:outline-none"
            }),
        }


class CustomDesignOrderForm(forms.ModelForm):
    class Meta:
        model = CustomDesignOrder
        fields = ["uploaded_image", "text_on_tshirt", "color", "size", "description", "address"]
        widgets = {
            "uploaded_image": forms.ClearableFileInput(attrs={
                "class": "w-full px-3 py-2 rounded border border-gray-300 bg-white focus:ring-2 focus:ring-blue-500 focus:outline-none"
            }),
            "text_on_tshirt": forms.TextInput(attrs={
                "placeholder": "Optional text on T-shirt",
                "class": "w-full px-3 py-2 rounded border border-gray-300 focus:ring-2 focus:ring-blue-500 focus:outline-none"
            }),
            "color": forms.Select(attrs={
                "class": "w-full px-3 py-2 rounded border border-gray-300 bg-white focus:ring-2 focus:ring-blue-500 focus:outline-none"
            }),
            "size": forms.Select(attrs={
                "class": "w-full px-3 py-2 rounded border border-gray-300 bg-white focus:ring-2 focus:ring-blue-500 focus:outline-none"
            }),
            "description": forms.Textarea(attrs={
                "rows": 3,
                "placeholder": "Optional detailed description",
                "class": "w-full px-3 py-2 rounded border border-gray-300 focus:ring-2 focus:ring-blue-500 focus:outline-none"
            }),
            "address": forms.TextInput(attrs={
                "placeholder": "Delivery address",
                "class": "w-full px-3 py-2 rounded border border-gray-300 focus:ring-2 focus:ring-blue-500 focus:outline-none"
            }),
        }
