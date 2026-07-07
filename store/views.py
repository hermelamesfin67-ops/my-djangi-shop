from django.http import JsonResponse
from .models import Product, CartItem, OrderItem, Cart, Order
# Create your views here.
from django.shortcuts import get_object_or_404
from django.views.decorators.csrf import csrf_exempt
from django .contrib.auth.decorators import login_required
def Checkout(request):
    cart = Cart.objects.get(user=request.user)
    cart_items = CartItem.objects.filter(cart=cart)

    if not cart_items.exists():
        return JsonResponse({"error": "Cart is empty"})

    total = 0
    order = Order.objects.create(
        user=request.user,
        status="pending"
    )
    for i in cart_items:
        if i.quantity > i.product.stock:
            return JsonResponse({"error": f"{i.product.name} is out of stock"})
    OrderItem.objects.create(
        order=order,
        product=i.product,
        quantity=i.quantity,
        price=i.product.price

    )
    total += i.product.price * i.quantity
    i.product.stock -= i.quantity
    i.product.save()

    order.total_price = total
    order.status = "completed"
    order.save

    cart_items.delete()
    return JsonResponse({
        "message": "Order completed successfully",
        "total_price": total
    })


def Product_views(request):
    products = Product.objects.all()
    data = []

    for p in products:
        data.append({
            "id": p.id,
            "name": p.name,
            "price": str(p.price),
            "stock": p.stock,
        })
    return JsonResponse(data, safe=False)


def Product_detail(request, product_id):
    p = get_object_or_404(Product, id=product_id)
    data = {
        "id": p.id,
        "name": p.name,
        "price": str(p.price),
        "stock": p.stock,
    }
    return JsonResponse(data)


def add_to_cart(request,product_id):
    product = get_object_or_404(Product, id=product_id)

    cart, created = Cart.objects.get_or_create(user=request.user)

    cart_item, created = CartItem.objects.get_or_create(
        cart=cart,
        product=product,
        defaults={"quantity": 1}

    )
    if not created:
        if cart_item.quantity < product.stock:
            cart_item.quantity += 1
            cart_item.save()
        else:
            return JsonResponse({"error":"not enough stock"})
    return JsonResponse ({"message":"Product added to cart"})
def view_cart(request):

    cart = get_object_or_404(Cart,user=request.user)
    items = CartItem.objects.filter(cart=cart)
    data=[]
    total=0
    for i in items:
        subtotal = i.product.price * i.quantity
        total += subtotal

        data.append({
            "product":i.product.name,
            "price":i.product.price,
            "quantity":i.quantity,
            "subtotal":subtotal,
        })
    return JsonResponse ({
        "items": data,
        "total_price":total
    })    

def remove_cart_item(request,item_id):
    item =get_object_or_404(CartItem, id=item_id, cart__user=request.user)
    item.delete()

    return JsonResponse ({"message":"item removed"})
@csrf_exempt
@login_required 

def update_cart(request,item_id):

    item = get_object_or_404(CartItem, id=item_id ,cart__user=request.user)

    quantity = int(request.POST.get("quantity"))

    if quantity <= 0:
        item.delete()
        return JsonResponse({"message":"Item removed"})
    if quantity > item.product.stock:
        return JsonResponse({"error":"not enough stock"})
    item.quantity = quantity
    item.save()
    
    return JsonResponse({"message":"Cart updated"})
