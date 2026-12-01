from django.db import models

# Create your models here.
class dress(models.Model):
    name=models.CharField(max_length = 50)
    color=models.CharField(max_length = 20)
    date_of_prepare=models.DateField()
    email=models.EmailField()
    phone=models.BigIntegerField()