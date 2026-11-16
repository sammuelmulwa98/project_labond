from django.db import models
from django.utils.text import slugify


# Create your models here.


class Service(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    slug = models.SlugField(unique=True, blank=True, null=True)
    icon = models.CharField(max_length=100, blank=True, help_text="Optional CSS icon class")
    image = models.ImageField(upload_to='services/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['title']

    def save(self, *args, **kwargs):
        if not self.slug:  # generate only if slug not already set
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title
