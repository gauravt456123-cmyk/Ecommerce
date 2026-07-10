from django.shortcuts import render, redirect,get_object_or_404
from django.contrib.auth.decorators import login_required
from orders.models import Order,OrderItem
from accounts.models import Address
from cart.models import Cart
from django.utils import timezone
from orders.utils import redeem
from django.http import HttpResponse
from django.db.models import F


 
@login_required
def make_payment(request):
    """
    Show payment method selection (GET).
    On POST: create the Order + OrderItems from the cart, then clear it.
    """
    address_id = request.session.get('selected_address_id')
    if not address_id:
        return redirect('select_address')
 
    address = get_object_or_404(Address, id=address_id, user=request.user)
 
    try:
        cart = Cart.objects.get(user=request.user)
    except Cart.DoesNotExist:
        return redirect('view_cart')
 
    total_price = float(cart.total_price())
    discount    = float(request.session.get('discount', 0))
    coupon = request.session.get("coupon_id","")
    final_price = max(total_price - discount, 0)
 
    if request.method == 'POST':
        payment_method = request.POST.get('payment_method', 'cod')

        if payment_method == 'cod':
            # ── Create the Order ──────────────────────────────────────
            order = Order.objects.create(
                user            = request.user,
                address         = address,
                total_amount    = round(total_price, 2),
                discount_amount = round(discount, 2),
                final_amount    = round(final_price, 2),
                coupon          = coupon,
                payment_method  = payment_method,
                status          = 'Pending',
            )
            # Note: Order.save() recalculates final_amount automatically via
            # the overridden save() method in models.py.
    
            # ── Create OrderItems from cart items ─────────────────────
            if coupon:
                try:
                    redeem(coupon)
                except Exception as e:
                    return HttpResponse("Unable to redeem coupon") 

            order.status = "Confirmed"
            order.save()

            cart_items = cart.items.all()
            for item in cart_items:
                order_item = OrderItem.objects.create(
                    order = order,
                    product = item.product,
                    quantity = item.quantity,
                    price = item.product.price

                )
                #update the sold quantity of each product
                item.product.__class__.objects.filter(
                    pk=item.product.pk
                ).update(
                    sold_quantity=F('sold_quantity') + item.quantity    #f is used to avoid race condition
                )

            # Clear Cart
            cart.items.all().delete()

            #clearing session data
            request.session.pop("coupon_id", None)
            request.session.pop("discount", None)
            request.session.pop("total_price", None)
            request.session.pop("final_price", None)

    
            return redirect('order_success', order_id=order.id)
        
        else:
            return HttpResponse("Online Payment is still not enabled please use COD")
 
    # GET — show payment page
    return render(request, 'payments/payment.html', {
        'total_price': round(total_price, 2),
        'discount':    round(discount, 2),
        'final_price': round(final_price, 2),
        'address':     address,
    })
 
 
