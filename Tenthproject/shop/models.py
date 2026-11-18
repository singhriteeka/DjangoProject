from django.db import models

# Create your models here.
class shop(models.Model):
    name=models.CharField(max_length=50)
    owner_name=models.CharField(max_length=50)
    starting_year=models.DateField()
    value=models.DecimalField(max_digits=10,decimal_places=2)
    owner_mail=models.EmailField()
    owner_phone=models.BigIntegerField()