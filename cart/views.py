from django.shortcuts import get_object_or_404, redirect,render
from django.contrib.auth.decorators import login_required
from .models import Cart, CartItem
from products.models import Product


@login_required
def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)

    cart, _ = Cart.objects.get_or_create(user=request.user)

    cart_item, created = CartItem.objects.get_or_create(
        cart=cart,
        product=product
    )

    if not created:
        cart_item.quantity += 1
        cart_item.save()

    return redirect(request.META.get('HTTP_REFERER', 'home'))

from django.contrib.auth.decorators import login_required

@login_required
def increase_quantity(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    cart = Cart.objects.get(user=request.user)

    cart_item = CartItem.objects.get(cart=cart, product=product)
    cart_item.quantity += 1
    cart_item.save()

    return redirect(request.META.get('HTTP_REFERER', 'home'))

@login_required
def decrease_quantity(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    cart = Cart.objects.get(user=request.user)

    cart_item = CartItem.objects.get(cart=cart, product=product)

    if cart_item.quantity > 1:
        cart_item.quantity -= 1
        cart_item.save()
    else:
        cart_item.delete()  # remove item if quantity = 0

    return redirect(request.META.get('HTTP_REFERER', 'home'))

@login_required
def cart_page(request):
    cart = Cart.objects.filter(user=request.user).first()

    context = {
        'cart': cart
    }

    return render(request, 'cart/view_cart.html', context)