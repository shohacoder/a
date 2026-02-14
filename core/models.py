from django.db import models

class Category(models.Model):
    name = models.CharField(155)
    description = models.TextField(blank=True, null=True)

class Product(models.Model):
    name = models.CharField(155)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField()
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    is_available = models.BooleanField(default=True)


