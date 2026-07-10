from django.shortcuts import render
from .utils import get_price
from products.models import Product

def home(request):
    data = get_price()
    products = Product.objects.order_by('-sold_quantity')[:3]
    data['products'] = products
    return render(request, 'core/home.html',data)

def faqs(request):
    return render(request,"core/faqs.html")