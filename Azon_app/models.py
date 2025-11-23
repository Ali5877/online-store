from django.db import models
from phonenumber_field.modelfields import PhoneNumberField

class Category (models.Model):
    category_name = models.CharField(max_length=100, unique=True)
    category_image = models.ImageField(upload_to='cut_images/')

    def __str__(self):
        return f'Категориянын аты: {self.category_name}'


class Product (models.Model):
    product_name = models.CharField(max_length=100, unique=True)
    price = models.DecimalField(decimal_places=2, max_digits=10)
    owner = models.CharField(max_length=50)
    image = models.ImageField(upload_to='product_photo', null=True, blank=True)
    phone_number = PhoneNumberField()
    product_type = models.BooleanField()
    description = models.TextField()
    created_date = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.product_name
        
# Create your models here.
