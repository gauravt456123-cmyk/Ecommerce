from django.urls import path
from .views import select_address,order_review,my_orders,order_success,order_detail

urlpatterns = [
    path('select-address',select_address,name='select_address'),
    path('order-review/',order_review,name='order_review'),
    path('my-orders/',my_orders,name='my_orders'),
    path('order-success/<int:order_id>/',order_success,name="order_success"),
    path('order-detail/<int:order_id>/',order_detail,name='order_detail'),
] 