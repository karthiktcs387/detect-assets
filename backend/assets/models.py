from django.db import models

class Asset(models.Model):
    asset_name = models.CharField(max_length=100)
    asset_type = models.CharField(max_length=50)
    assigned_to = models.CharField(max_length=100)
    status = models.CharField(max_length=50)

    def __str__(self):
        return self.asset_name
# Create your models here.
