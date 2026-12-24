from django.db import models
from django.contrib.auth.models import AbstractUser
from django.contrib.auth.models import UserManager

#Defining for set the superusers role as admin
class CustomUserManager(UserManager):

    def create_superuser(self, username, email=None, password=None, **extra_fields):
        extra_fields.setdefault('role', 'admin')

        return super().create_superuser(
            username,
            email,
            password,
            **extra_fields
        )

class Company(models.Model):
    name = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class User(AbstractUser):
    ROLE_CHOICES=(
        ('admin','Admin'),
        ('manager','Manager'),
        ('staff','Staff'),
    )
    company = models.ForeignKey(Company, on_delete=models.CASCADE,null=True,blank=True,related_name='users')
    role = models.CharField(max_length=20,choices=ROLE_CHOICES,default='staff')
    phone = models.CharField(max_length=20,blank=True)
    objects = CustomUserManager()

    def __str__(self):
        return self.username