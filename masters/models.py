import io
from pathlib import Path

from django.conf import settings
from django.core.files.base import ContentFile
from django.db import models
from django.db.models import Avg
from PIL import Image


class ServiceType(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name


class MasterProfile(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="master_profile"
    )
    phone = models.CharField(max_length=30, blank=True)
    services = models.ManyToManyField(ServiceType, related_name="masters", blank=True)
    short_description = models.TextField(blank=True)
    location = models.CharField(max_length=100, blank=True)

    def __str__(self):
        return f"{self.user.username} profili"

    def average_rating(self):
        from reviews.models import Review

        rating = (
            Review.objects.filter(master=self)
            .aggregate(avg=Avg("rating"))
            .get("avg")
        )
        return round(rating, 1) if rating else None


class PortfolioImage(models.Model):
    master = models.ForeignKey(
        MasterProfile, on_delete=models.CASCADE, related_name="portfolio_images"
    )
    image = models.ImageField(upload_to="portfolio/")
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.master.user.username} rasimi"

    def save(self, *args, **kwargs):
        if self.image and not kwargs.pop("skip_processing", False):
            img = Image.open(self.image)
            img = img.convert("RGB")
            img.thumbnail((1280, 1280))
            buffer = io.BytesIO()
            img.save(buffer, format="JPEG", optimize=True, quality=75)
            buffer.seek(0)
            filename = f"{Path(self.image.name).stem}.jpg"
            self.image.save(filename, ContentFile(buffer.read()), save=False)
        super().save(*args, **kwargs)
