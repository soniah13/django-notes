from django.db import models
from cloudinary.models import CloudinaryField

# Create your models here.
class User(models.Model):
    ROLES = (
         ('Admin', "admin"),
        ("Teacher", "teacher"),
        ("Parent", "parent"),
        ("Student", "student"),
        )
 
    first_name = models.CharField(max_length=20)
    last_name = models.CharField(max_length=20)
    email = models.EmailField(unique=True)
    phone_number = models.IntegerField()
    role = models.CharField(choices=ROLES, max_length=50, default="student")
    profile_picture = CloudinaryField("image",null=True)
    def __str__(self):
        return self.first_name
    
