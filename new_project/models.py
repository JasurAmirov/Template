from django.db import models
from django.utils import timezone


class Category(models.Model):
    name = models.CharField(max_length=120)

    def str(self):
        return self.name


class New(models.Model):
    class Status(models.TextChoices):
        Draft = 'DT', "Draft"
        Pulished = "PB", "Published"

    title = models.CharField(max_length=120)
    slug = models.SlugField(max_length=120)
    body = models.TextField()
    image = models.ImageField(upload_to='news/images/')
    created_at = models.DateTimeField(auto_now_add=True)
    update_at = models.DateTimeField(auto_now=True)
    published_at = models.DateTimeField(timezone.now)
    status = models.CharField(max_length=2, choices=Status.choices)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)

    class Meta:
        ordering = ["-published_at"]

    def str(self):
        return self.title


from django.db import models

# Create your models here.
