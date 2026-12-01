from django.db import models

# Create your models here.
class Dress(models.Model):
    name=models.CharField(max_length=150)
    cost=models.DecimalField(max_digits=10, decimal_places=2)
    email=models.EmailField()
    phone=models.CharField(max_length=15)
    rating=models.FloatField()