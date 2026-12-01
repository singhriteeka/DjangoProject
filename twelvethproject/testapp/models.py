from django.db import models

# Create your models here.
class Student(models.Model):
    name=models.CharField(max_length=50)
    address=models.TextField()
    branch=models.CharField(max_length=100)
    email=models.EmailField()
    phone=models.CharField(max_length=50)
    dob=models.DateField()