from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate,logout
from django.contrib import messages
from .models import User,Address
import random


def register_view(request):
    if request.method == 'POST':
        username = request.POST.get('email')  # optional if you want
        email = request.POST.get('email')
        phone = request.POST.get('phone_number')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        # validations
        if password != confirm_password:
            messages.error(request, "Passwords do not match")
            return redirect('register')

        if User.objects.filter(email=email).exists():
            messages.error(request, "Email already exists")
            return redirect('register')

        if User.objects.filter(phone_number=phone).exists():
            messages.error(request, "Phone number already exists")
            return redirect('register')
        otp = str(random.randint(100000, 999999))

        # store data in session
        request.session['register_data'] = {
            'username': username,
            'email': email,
            'phone': phone,
            'password': password,
            'otp': otp
        }
        print(f"otp : {otp}")

        return redirect('verify_otp')

    return render(request, 'accounts/register.html')

def verify_otp_view(request):
    if request.method == 'POST':
        entered_otp = request.POST.get('otp')
        data = request.session.get('register_data')

        if not data:
            return redirect('register')

        if entered_otp == data['otp']:
            # create user
            user = User.objects.create_user(
                username=data['username'],
                email=data['email'],
                password=data['password'],
                phone_number=data['phone']
            )

            # clear session
            del request.session['register_data']

            messages.success(request, "Account created successfully!")
            return redirect('login')

        else:
            messages.error(request, "Invalid OTP")

    return render(request, 'accounts/verify_otp.html')


def login_view(request):
    if request.method == 'POST':
        identifier = request.POST.get('identifier')
        password = request.POST.get('password')

        user = None

        try:
            if '@' in identifier:
                # Treat as email
                user_obj = User.objects.get(email=identifier)
            else:
                # Treat as phone
                user_obj = User.objects.get(phone_number=identifier)

            user = authenticate(request, username=user_obj.username, password=password)

        except User.DoesNotExist:
            user = None

        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            messages.error(request, "Invalid credentials")
            return redirect('login')

    return render(request, 'accounts/login.html')


def logout_view(request):
    logout(request)
    return redirect('home')


def add_address(request):
    if request.method == "POST":
        delivery_phone = request.POST.get("delivery_phone")
        house_number = request.POST.get("house_number")
        locality = request.POST.get("locality")
        city = request.POST.get("city")
        state = request.POST.get("state")
        pincode = request.POST.get("pincode")

        Address.objects.create(
            user=request.user,
            delivery_phone=delivery_phone,
            house_number=house_number,
            locality=locality,
            city=city,
            state=state,
            pincode=pincode
        )

        return redirect('select_address')  # back to address list

    return render(request, "accounts/add_address.html")