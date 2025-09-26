from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.
class User(AbstractUser):
    Role_Choices = (('user','User'),('admin','Admin'))
    role = models.CharField(max_length=10,choices=Role_Choices,default='user')

