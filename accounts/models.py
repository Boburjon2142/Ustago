from django.contrib.auth.models import AbstractUser
from django.db import models


class CustomUser(AbstractUser):
    ROLE_MASTER = "master"
    ROLE_CLIENT = "client"
    ROLE_CHOICES = [
        (ROLE_MASTER, "Usta"),
        (ROLE_CLIENT, "Mijoz"),
    ]

    role = models.CharField(max_length=10, choices=ROLE_CHOICES)

    def is_master(self):
        return self.role == self.ROLE_MASTER

    def is_client(self):
        return self.role == self.ROLE_CLIENT
