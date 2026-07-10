from django.shortcuts import get_object_or_404, redirect,render
from django.http import JsonResponse
from django.contrib.auth.decorators import login_required
from .models import Cart, CartItem
from products.models import Product


def is_ajax(request):
    """True when the request comes from our fetch() calls."""
    return request.headers.get('X-Requested-With') == 'XMLHttpRequest'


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

    if is_ajax(request):
        return JsonResponse({'quantity': cart_item.quantity})

    return redirect(request.META.get('HTTP_REFERER', 'home'))


@login_required
def increase_quantity(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    cart = Cart.objects.get(user=request.user)

    cart_item = CartItem.objects.get(cart=cart, product=product)
    cart_item.quantity += 1
    cart_item.save()

    if is_ajax(request):
        return JsonResponse({
            'quantity':   cart_item.quantity,
            'item_total': float(cart_item.total_price()),        # unit_price x qty
            'cart_total': float(cart_item.cart.total_price()),   # sum of all items
        })

    return redirect(request.META.get('HTTP_REFERER', 'home'))

@login_required
def decrease_quantity(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    cart = Cart.objects.get(user=request.user)

    cart_item = CartItem.objects.get(cart=cart, product=product)

    if cart_item.quantity > 1:
        cart_item.quantity -= 1
        cart_item.save()
        removed = False
        quantity = cart_item.quantity
        item_total = float(cart_item.total_price())
        cart_total = float(cart_item.cart.total_price())
        
    else:
        removed = True
        quantity = 0
        item_total = 0
        cart_total = float(cart.total_price())
        cart_item.delete()  # remove item if quantity = 0

    if is_ajax(request):
        return JsonResponse({
            'quantity':   quantity,
            'item_total': item_total,
            'cart_total': cart_total,
            'removed':    removed,
        })

    return redirect(request.META.get('HTTP_REFERER', 'home'))

@login_required
def cart_page(request):
    cart = Cart.objects.filter(user=request.user).first()

    context = {
        'cart': cart
    }

    return render(request, 'cart/view_cart.html', context)