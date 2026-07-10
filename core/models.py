from django.db import models

# Create your models here.

class MetalPrice(models.Model):
    gold_price = models.DecimalField(max_digits=10,decimal_places=2)
    silver_price = models.DecimalField(max_digits=10,decimal_places=2)
    updated_at = models.DateTimeField(auto_now=True)

