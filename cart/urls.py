from django.urls import path
from .views import add_to_cart,increase_quantity,decrease_quantity,cart_page

urlpatterns = [
    path('product/<int:product_id>/', add_to_cart, name='add_to_cart'),
    path('increase/<int:product_id>/', increase_quantity, name='increase_quantity'),
    path('decrease/<int:product_id>/', decrease_quantity, name='decrease_quantity'),
    path('view/',cart_page,name='view_cart'),
]