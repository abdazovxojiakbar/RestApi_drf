from django.db import models
from django.db.models import Model


class Products(Model):
    title=models.CharField(max_length=200)
    price=models.DecimalField(max_digits=10,decimal_places=2)
    quantity=models.IntegerField()

    def __str__(self):
        return self.title

class Order(Model):
    product = models.ForeignKey(Products, on_delete=models.CASCADE)
    quantity = models.IntegerField()

