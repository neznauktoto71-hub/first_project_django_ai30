from django.db import models
from django.db.models import IntegerField
from phonenumber_field.modelfields import PhoneNumberField

class Category(models.Model):
    category_name = models.CharField(max_length=32, unique=True)

    def __str__(self):
        return self.category_name

class Product(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    product_name = models.CharField(max_length=32)
    product_image = models.ImageField()
    phone_number = PhoneNumberField(region='KG', default='+996')
    owner = models.CharField(max_length=32)
    description = models.TextField()
    price = models.PositiveSmallIntegerField(default=0)

    def __str__(self):
        return f'{self.category} {self.product_name}'
