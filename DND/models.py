from django.db import models
from django.utils import timezone

# Create your models here.
class PowerCell(models.Model):
    value = models.IntegerField(default=0)
    active = models.BooleanField(default=False)
    lastScan = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"id: {self.id}, value: {self.value}, active: {self.active}"
