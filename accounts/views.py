from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate,logout
from django.contrib import messages
from .models import User,Address
import random
from django.contrib.auth.decorators import login_required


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

        if user is not None and not user.is_staff:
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
    next_url = request.POST.get('next') or request.GET.get('next') or 'my_profile'

    if request.method == "POST":
        house_number   = request.POST.get('house_number',   '').strip()
        locality       = request.POST.get('locality',       '').strip()
        city           = request.POST.get('city',           '').strip()
        state          = request.POST.get('state',          '').strip()
        pincode        = request.POST.get('pincode',        '').strip()
        delivery_phone = request.POST.get('delivery_phone', '').strip()

        if not all([house_number, locality, city, state, pincode, delivery_phone]):
            messages.error(request, 'All address fields are required.')
            return redirect(next_url)

        if len(pincode) != 6 or not pincode.isdigit():
            messages.error(request, 'PIN code must be exactly 6 digits.')
            return redirect(next_url)

        Address.objects.create(
            user=request.user,
            house_number=house_number,
            locality=locality,
            city=city,
            state=state,
            pincode=pincode,
            delivery_phone=delivery_phone,
        )
        messages.success(request, 'Address saved successfully.')
        return redirect(next_url)

    return render(request, "accounts/add_address.html")


@login_required
def my_profile(request):
    user = request.user

    if request.method == 'POST':
        form_type = request.POST.get('form_type')

        # ── Handle personal info update ───────────────────────
        if form_type == 'personal':
            first_name = request.POST.get('first_name', '').strip()
            last_name  = request.POST.get('last_name',  '').strip()

            if not first_name or not last_name:
                messages.error(request, 'First name and last name are required.')
                return redirect('my_profile')

            user.first_name = first_name
            user.last_name  = last_name
            user.save(update_fields=['first_name', 'last_name'])

            messages.success(request, 'Profile updated successfully.')
            return redirect('my_profile')


    # ── GET: render page ──────────────────────────────────────
    addresses = Address.objects.filter(user=user)

    context = {
        'addresses': addresses,
    }
    return render(request, 'accounts/profile.html', context)


@login_required
def delete_address(request, address_id):
    address = get_object_or_404(Address, id=address_id, user=request.user)

    if request.method == 'POST':
        address.delete()
        messages.success(request, 'Address removed.')

    return redirect('my_profile')