from django.shortcuts import render, redirect,get_object_or_404
from accounts.models import Address
from cart.models import Cart
from .models import Order
from .utils import enquiry,redeem
from django.contrib.auth.decorators import login_required

@login_required
def select_address(request):
    user = request.user
    addresses = user.addresses.all() 

    if request.method == "POST":
        address_id = request.POST.get("address")

        if address_id:
            request.session['selected_address_id'] = address_id
            return redirect('order_review')  

    return render(request, "orders/select_address.html", {
        "addresses": addresses
    })

@login_required
def order_review(request):

    if request.method == "POST":
        giftcard = request.POST.get("giftcard")
        pin = request.POST.get('pin')
        
        coupon = enquiry(giftcard,pin)

        if coupon["valid"]:
            request.session["giftcard"] = giftcard
            request.session["pin"] = pin
            request.session["discount"] = coupon["discount"]
        
    user = request.user

    # 🛒 Get Cart
    cart = Cart.objects.filter(user=user).first()

    if not cart:
        return redirect('cart')

    cart_items = cart.items.all()
    total_price = cart.total_price()

    # 🏠 Get Selected Address from session
    address_id = request.session.get('selected_address_id')

    if not address_id:
        return redirect('select_address')

    address = Address.objects.filter(id=address_id, user=user).first()

    if not address:
        return redirect('select_address')

    # 🎟️ Coupon Handling
    giftcard = request.session.get('giftcard',"")
    discount = request.session.get('discount', 0)

    # 💰 Final Price
    final_price = total_price - discount
    request.session['total_price'] = str(total_price)
    request.session['final_price'] = str(final_price)

    context = {
        'cart_items': cart_items,
        'total_price': total_price,
        'discount': discount,
        'final_price': final_price,
        'address': address,
        'giftcard': giftcard,
    }

    return render(request, 'orders/order_review.html', context)

@login_required
def order_success(request, order_id):
    """Show the order confirmation page."""
    order = get_object_or_404(Order, id=order_id, user=request.user)
    return render(request, 'orders/order_successful.html', {'order_id': order.id})

@login_required
def my_orders(request):
    """
    Display all orders placed by the logged-in user.
    """

    orders = (
        Order.objects
        .filter(user=request.user)
        .select_related("address")
        .prefetch_related(
            "items",
            "items__product",
            "items__product__images"
        )
        .order_by("-order_date")
    )

    context = {
        "orders": orders
    }

    return render(request, "orders/my_orders.html", context)

@login_required
def order_detail(request, order_id):
    """
    Show full details of a single order.
    Only the owner can view their own order.
    """
    order = get_object_or_404(
        Order.objects
        .prefetch_related('items__product__images')
        .select_related('address'),
        id=order_id,
        user=request.user,
    )
    return render(request, 'orders/order_detail.html', {'order': order})
 