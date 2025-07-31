
from django.db import models

class Product(models.Model):
    name = models.CharField(max_length=80, unique=True)
    price = models.FloatField()
    quantity = models.IntegerField()
    in_stock = models.BooleanField(default=True)

    def __str__(self):
        return self.name
