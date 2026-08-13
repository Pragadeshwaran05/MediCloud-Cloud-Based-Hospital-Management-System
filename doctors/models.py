from django.db import models
from django.conf import settings


class Doctor(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )
    specialization = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    experience_years = models.PositiveIntegerField(default=0)
    profile_image = models.ImageField(
        upload_to='doctor_profiles/',
        null=True,
        blank=True
    )

    def __str__(self):
        return f"Dr. {self.user.username} - {self.specialization}"