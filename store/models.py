from django.db import models
from django.contrib.auth.models import User

# Create your models here.


class Product(models.Model):
    name = models.CharField(max_length=200)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.PositiveIntegerField()

    def __str__(self):
        return self.name


class Cart(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)

    def __str__(self):
        return f"Cart of {self.user}"


class CartItem(models.Model):
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)

    
    def total_price(self):
        return f"price{self.product.price * self.quantity}"

   # def __str__(self):
        #return f" {self.product.name * self.quantity}"


class Order(models.Model):

    STATUS_CHOICE = [
        ('pending', 'Pending'),
        ('completed', 'Completed'),
        ]
    DELIVERY_CHOICE= [
        ("delivery","Physical Delivery"),
        ("pickup","Pickup"),
        ]
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    
    created_at = models.DateTimeField(auto_now_add=True)   
    total_price = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    status = models.CharField(max_length=20,
                              choices=STATUS_CHOICE, default='Pending')
    delivery_method = models.CharField(max_length=20,
                                       choices=DELIVERY_CHOICE,default="pickup")
    def __str__(self):
        return f"Order {self.id} - {self.user}"
class OrderItem(models.Model):
    order =models.ForeignKey(Order,on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    price =models.DecimalField(max_digits=10,decimal_places=2, default=0)

    def __str__(self):
        return f"{self.product.name * self.quantity}"