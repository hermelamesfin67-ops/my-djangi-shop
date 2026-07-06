from django.contrib import admin
from .models import Product, Cart, CartItem, Order, OrderItem
# Register your models here.


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name',
                    'price',
                    'stock',
                    )
    search_fields = ("name",)
    list_filter = ("price", "stock",)


@admin.register(Cart)
class CartAdmin(admin.ModelAdmin):
    list_display = ('user',)


@admin.register(CartItem)
class CartItemAdmin(admin.ModelAdmin):
    list_display = ('cart',
                    'product',
                    'quantity',
                    'total_price',
                    )
    search_fields = ("product_name",)



class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id',
                    'user',
                    
                    'status',
                    'created_at',
                    
                    )
    search_fields = ("user_username",)
    list_filter = ("status",)
    inlines = [OrderItemInline]

