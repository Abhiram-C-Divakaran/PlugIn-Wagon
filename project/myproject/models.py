from django.db import models

# Create your models here.
class boys(models.Model):
    fname=models.CharField(max_length=100)
    age=models.CharField(max_length=100)
    email=models.CharField(max_length=100)
    phone=models.CharField(max_length=100)
    sex=models.CharField(max_length=100)
