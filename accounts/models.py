from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.


# Extend default User
class User(AbstractUser):
    date_joined = models.DateTimeField(auto_now_add=True)

class Role(models.Model):
    name = models.CharField(max_length=50, unique=True)

    def __str__(self):
        return self.name
    
class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="profile")
    role = models.ForeignKey(Role, on_delete=models.SET_NULL, null=True, related_name="profiles")
    mobile_number = models.CharField(max_length=15, blank=True, null=True)
    office_address = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"{self.user.username} ({self.role})"