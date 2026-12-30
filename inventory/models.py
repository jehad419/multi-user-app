from itertools import product
from pyexpat import model
from unicodedata import category

from django.db import models
from accounts.models import Company

class Customer(models.Model):
    company = models.ForeignKey(Company, on_delete=models.CASCADE,related_name='customer')
    name = models.CharField(max_length=200)
    email = models.EmailField(blank=True, null=True)
    phone = models.CharField(max_length=20, blank=True)
    address = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add =True)

    def __str__(self):
        return self.name

class Category(models.Model):
    company = models.ForeignKey(Company, on_delete=models.CASCADE, related_name='category')
    name = models.CharField(max_length=150)

    def __str__(self):
        return self.name

class Product(models.Model):
    company = models.ForeignKey(Company, on_delete=models.CASCADE, null=True, related_name='product')
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, related_name='product')
    name = models.CharField(max_length=200)
    sku = models.CharField(max_length=50)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock_quantity = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
