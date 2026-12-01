from django.db import models

# Create your models here.
class Student(models.Model) :
    name = models.CharField(max_length=250)
    phone = models.CharField(max_length=50)
    email = models.EmailField()
    address = models.TextField()
    dob = models.DateField()
    branch = models.CharField(max_length=10)