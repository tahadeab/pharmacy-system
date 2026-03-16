from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    class Role(models.TextChoices):
        ADMIN = 'ADMIN', 'Admin'
        PHARMACIST = 'PHARMACIST', 'Pharmacist'
        CASHIER = 'CASHIER', 'Cashier'
        VIEWER = 'VIEWER', 'Viewer'

    role = models.CharField(
        max_length=20,
        choices=Role.choices,
        default=Role.VIEWER
    )
    phone = models.CharField(max_length=15, blank=True)

    def is_admin(self):
        return self.role == self.Role.ADMIN

    def is_pharmacist(self):
        return self.role == self.Role.PHARMACIST

    def is_cashier(self):
        return self.role == self.Role.CASHIER

    def is_viewer(self):
        return self.role == self.Role.VIEWER
