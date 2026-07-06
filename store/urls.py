from django. urls import path
from . import views

urlpatterns = [
    path('check/', views.Checkout,name="Checkout"),
    path('product/',views.Product_views,name="`Product_views"),
    path('products/<int:product_id>/',views.Product_detail, name="Products_detail"),
    path('cart/',views.view_cart ,name="view_cart"),
    path('cart/add/<int:product_id>/',views.add_to_cart,name="add_to_cart"),
    path('cart/remove/<int:item_id>/',views.remove_cart_item,name="remove_cart"),
    path('cart/update/<int:item_id>/',views.update_cart,name="update_cart"),
]
