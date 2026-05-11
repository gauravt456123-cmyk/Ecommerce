from django.shortcuts import render, redirect
from accounts.models import Address
from cart.models import Cart
from .utils import enquiry,redeem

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


def order_review(request):

    if request.method == "POST":
        coupon_id = request.POST.get("coupon")
        
        coupon = enquiry(coupon_id)

        if coupon["valid"]:
            request.session["coupon_id"] = coupon_id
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
    coupon_id = request.session.get('coupon_id',"")
    discount = request.session.get('discount', 0)

    # 💰 Final Price
    final_price = total_price - discount

    context = {
        'cart_items': cart_items,
        'total_price': total_price,
        'discount': discount,
        'final_price': final_price,
        'address': address,
        'coupon': coupon_id,
    }

    return render(request, 'orders/order_review.html', context)


def place_order(request):
    return ""


