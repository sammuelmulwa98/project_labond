from django.db import models
from django.contrib.auth.models import User
from django.utils.text import slugify
from imagekit.models import ImageSpecField
from imagekit.processors import ResizeToFill

# Create your models here.


class BlogPost(models.Model):
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name="blog_posts")
    title = models.CharField(max_length=200)
    slug = models.CharField(max_length=200)
    content = models.TextField()
    cover_image = models.ImageField(upload_to='blog/', blank=True, null=True)

    # Thumbnail version one
    cover_image_thumbnail = ImageSpecField(
        source='cover_image',
        processors=[ResizeToFill(196, 110)],
        format='PNG',
        options={'quality': 90}
    )
    # Thumbnail version one
    cover_image_thumbnail_two = ImageSpecField(
        source='cover_image',
        processors=[ResizeToFill(600, 400)],
        format='PNG',
        options={'quality': 90}
    )

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title


