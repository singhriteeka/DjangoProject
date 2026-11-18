from django.db import models

# Create your models here.
class Book(models.Model):
    title=models.CharField(max_length=50),
    author=models.CharField(max_length=50)
    publication_date=models.DateField()
    price=models.DecimalField(max_digits=10,decimal_places=2)
    author_mail=models.EmailField()
    author_phone=models.BigIntegerField()