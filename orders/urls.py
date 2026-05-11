from django.urls import path
from .views import select_address,order_review,place_order

urlpatterns = [
    path('select-address',select_address,name='select_address'),
    path('order-review/',order_review,name='order_review'),
    path('place-order',place_order,name="place_order"),
]