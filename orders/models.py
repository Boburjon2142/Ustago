from django.conf import settings
from django.db import models

from masters.models import MasterProfile, ServiceType


class Order(models.Model):
    client = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="orders"
    )
    service_type = models.ForeignKey(ServiceType, on_delete=models.CASCADE)
    location = models.CharField(max_length=120)
    note = models.TextField()
    budget = models.CharField(max_length=50, blank=True)
    selected_master = models.ForeignKey(
        MasterProfile,
        on_delete=models.SET_NULL,
        related_name="awarded_orders",
        null=True,
        blank=True,
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.service_type} - {self.client}"


class OrderApplication(models.Model):
    order = models.ForeignKey(
        Order, on_delete=models.CASCADE, related_name="applications"
    )
    master = models.ForeignKey(
        MasterProfile, on_delete=models.CASCADE, related_name="applications"
    )
    message = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("order", "master")

    def __str__(self):
        return f"{self.master} -> {self.order}"
