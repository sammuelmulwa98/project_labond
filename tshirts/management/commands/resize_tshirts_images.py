from django.core.management.base import BaseCommand
from tshirts.models import AvailableDesign, CustomDesignOrder
from PIL import Image
import os


class Command(BaseCommand):
    help = "Resize all existing T-shirt images to 196x110"

    def handle(self, *args, **kwargs):
        output_size = (196, 196)

        # Resize Available Designs
        self.stdout.write("Resizing AvailableDesign images...")
        for design in AvailableDesign.objects.all():
            if design.image and os.path.isfile(design.image.path):
                img = Image.open(design.image.path)
                img = img.resize(output_size, Image.Resampling.LANCZOS)
                img.save(design.image.path)
                self.stdout.write(f"✅ Resized: {design.title}")

        # Resize Custom Design Orders
        self.stdout.write("Resizing CustomDesignOrder images...")
        for order in CustomDesignOrder.objects.all():
            if order.uploaded_image and os.path.isfile(order.uploaded_image.path):
                img = Image.open(order.uploaded_image.path)
                img = img.resize(output_size, Image.Resampling.LANCZOS)
                img.save(order.custom_image.path)
                self.stdout.write(f"✅ Resized custom order for: {order.user.username}")

        self.stdout.write(self.style.SUCCESS("🎉 All images resized successfully!"))
