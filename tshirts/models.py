from django.db import models
from django.contrib.auth.models import User
from PIL import Image


# =============================
# 1. Available Designs (Admin)
# =============================
class AvailableDesign(models.Model):
    title = models.CharField(max_length=100)
    image = models.ImageField(upload_to="tshirts/available_designs/")
    description = models.TextField(blank=True, null=True)
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)

        # resize the uploaded image
        if self.image:
            img = Image.open(self.image.path)
            output_size = (196, 196)
            img = img.resize(output_size, Image.Resampling.LANCZOS)
            img.save(self.image.path)

    def __str__(self):
        return self.title


# ==========================================
# 2. Orders for Available La’Bond Designs
# ==========================================
class AvailableDesignOrder(models.Model):
    SIZE_CHOICES = [
        ("s", "Small"),
        ("m", "Medium"),
        ("l", "Large"),
        ("xl", "Extra Large"),
        ("xxl", "2X Large"),
    ]
    COLOR_CHOICES = [
        ("white", "White"),
        ("black", "Black"),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    design = models.ForeignKey(AvailableDesign, on_delete=models.CASCADE)

    text_on_tshirt = models.CharField(max_length=200, blank=True, null=True)
    color = models.CharField(max_length=10, choices=COLOR_CHOICES, default="white")
    size = models.CharField(max_length=5, choices=SIZE_CHOICES, default="m")
    address = models.CharField(max_length=255)

    placed_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, default="Pending")  # Pending, Processing, Completed

    def __str__(self):
        return f"{self.user.username} - {self.design.title} ({self.size}, {self.color})"


# ==========================================
# 3. Custom Client-Uploaded Designs
# ==========================================
class CustomDesignOrder(models.Model):
    SIZE_CHOICES = [
        ("s", "Small"),
        ("m", "Medium"),
        ("l", "Large"),
        ("xl", "Extra Large"),
        ("xxl", "2X Large"),
    ]
    COLOR_CHOICES = [
        ("white", "White"),
        ("black", "Black"),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    uploaded_image = models.ImageField(upload_to="tshirts/custom_designs/")
    text_on_tshirt = models.CharField(max_length=200, blank=True, null=True)
    color = models.CharField(max_length=10, choices=COLOR_CHOICES, default="white")
    size = models.CharField(max_length=5, choices=SIZE_CHOICES, default="m")
    description = models.TextField(blank=True, null=True)
    address = models.CharField(max_length=255)

    placed_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, default="Pending")  # Pending, Processing, Completed

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)

        if self.uploaded_image:
            img = Image.open(self.uploaded_image.path)
            output_size = (196, 196)
            img = img.resize(output_size, Image.Resampling.LANCZOS)
            img.save(self.uploaded_image.path)

    def __str__(self):
        return f"{self.user.username} - Custom Design ({self.size}, {self.color})"
