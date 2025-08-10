from django.db import models

# Create your models here.
class Contact(models.Model):
    Fullname = models.CharField(max_length=100)
    Email = models.EmailField()
    phonenumber = models.CharField(max_length=12)
    Message = models.TextField()

    def __str__(self):
        return self.Fullname