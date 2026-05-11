from django.shortcuts import render, get_object_or_404
from .models import Product
from cart.models import Cart,CartItem

# Create your views here.

def products(request):
    products = Product.objects.all()
    return render(request,"products/products.html",{"products":products})


def product_detail(request, id):
    product = get_object_or_404(Product, id=id)
    cart_item = None

    if request.user.is_authenticated:
        cart = Cart.objects.filter(user=request.user).first()
        if cart:
            cart_item = CartItem.objects.filter(cart=cart, product=product).first()

    context = {
        'product': product,
        'cart_item': cart_item
    }

    return render(request, 'products/product_detail.html', context)