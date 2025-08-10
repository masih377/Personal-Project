from django.db import models
from django.contrib.auth.models import User
# Create your models h
class Users(models.Model):
    user = models.OneToOneField(User,on_delete=models.CASCADE)
    email = models.EmailField(unique=True)
    name = models.CharField(max_length=100)
    phone_number = models.CharField(max_length=15 , default=1)

    def __str__(self):
        return self.name