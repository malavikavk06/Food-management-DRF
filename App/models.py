from django.db import models
from django.contrib.auth.models import User
# Create your models here.

class Category(models.Model):
    category_name=models.CharField(max_length=50,unique=True)

    def __str__(self):
        return self.category_name

class OrderModel(models.Model):
    STATUS_CHOICES=(
        ("pending","pending"),
        ("confirmed","confirmed"),
        ("prepairing","prepairing"),
        ("delivered","delivered"),
        ("cancelled","cancelled")
    )
    category=models.ForeignKey(Category,on_delete=models.CASCADE)
    owner=models.ForeignKey(User,on_delete=models.CASCADE)
    customer_name=models.CharField(max_length=50)
    food_name=models.CharField(max_length=50)
    category=models.CharField(max_length=50)
    quantity=models.IntegerField()
    price=models.DecimalField(max_digits=4,decimal_places=1)
    order_date=models.DateField(auto_now_add=True)
    delivery_address=models.TextField()
    status=models.CharField(max_length=30,default="pending",choices=STATUS_CHOICES)


    def __str__(self):
        return f"{self.owner.customer_name} - {self.category.category_name}"


