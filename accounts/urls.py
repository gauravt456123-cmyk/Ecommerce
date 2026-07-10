from django.urls import path
from .views import login_view,register_view,logout_view,verify_otp_view,add_address,my_profile,delete_address

urlpatterns = [
    path('login/', login_view, name='login'),
    path('register/',register_view,name="register"),
    path('logout/',logout_view,name="logout"),
    path('verify-otp/', verify_otp_view, name='verify_otp'),
    path('add-address/',add_address,name="add_address"),
    path('profile/',my_profile,name='my_profile'),
    path('delete-address/<int:address_id>/',delete_address,name='delete_address')
]