from django.db import models
from Subs.models import Users
# Create your models here.
class Projects(models.Model):
    subs = models.ForeignKey(Users, on_delete=models.CASCADE)
    project_name = models.CharField(max_length=100)
    discription = models.TextField()
    img = models.ImageField(upload_to='images/%Y/%m/%d')

    def __str__(self):
        return self.project_name
