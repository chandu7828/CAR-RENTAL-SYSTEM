from django.shortcuts import render, redirect, get_object_or_404
from .models import Car, Booking, SupportMessage
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import authenticate, login
from django.contrib.auth.models import User
from django.contrib.auth import logout


# Landing Page
def landing_page(request):
    return render(request, "landing.html")


# User Signup
def signup(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = UserCreationForm()

    return render(request, 'signup.html', {'form': form})

def user_login(request):

    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('/home/')
        else:
            return render(request, "registration/login.html", {"error": "Invalid username or password"})

    return render(request, "registration/login.html")

# Home Page (Car Listing)
def home(request):

    cars = Car.objects.all()

    pending_cars = Booking.objects.filter(status="Pending").values_list('car_id', flat=True)

    return render(request, 'home.html', {
        'cars': cars,
        'pending_cars': pending_cars
    })

# Admin Dashboard
@login_required
def admin_dashboard(request):

    bookings = Booking.objects.all()
    users = User.objects.all()
    cars = Car.objects.all()
    messages = SupportMessage.objects.all()

    total_users = users.count()
    total_cars = cars.count()
    total_bookings = bookings.count()
    pending_bookings = bookings.filter(status="Pending").count()

    available_cars = cars.filter(status="available").count()
    not_available_cars = cars.filter(status="not_available").count()

    return render(request, "admin_dashboard.html", {
        "bookings": bookings,
        "users": users,
        "cars": cars,
        "messages": messages,
        "total_users": total_users,
        "total_cars": total_cars,
        "total_bookings": total_bookings,
        "pending_bookings": pending_bookings,
        "available_cars": available_cars,
        "not_available_cars": not_available_cars
    })


# =========================
# ADMIN CAR MANAGEMENT
# =========================

# Add New Car
@login_required
def add_car(request):

    if request.method == "POST":

        car_name = request.POST['car_name']
        brand = request.POST['brand']
        price = request.POST['price']
        fuel = request.POST['fuel']
        seats = request.POST['seats']
        image = request.FILES.get('image')

        Car.objects.create(
            car_name=car_name,
            brand=brand,
            price_per_day=price,
            fuel_type=fuel,
            seats=seats,
            image=image,
            status="available"
        )

        return redirect('admin_dashboard')

    return render(request, "add_car.html")


# Update Car
@login_required
def update_car(request, car_id):

    car = get_object_or_404(Car, id=car_id)

    if request.method == "POST":

        car.car_name = request.POST['car_name']
        car.brand = request.POST['brand']
        car.price_per_day = request.POST['price']
        car.fuel_type = request.POST['fuel']
        car.seats = request.POST['seats']
        car.status = request.POST['status']

        if request.FILES.get('image'):
            car.image = request.FILES['image']

        car.save()

        return redirect('admin_dashboard')

    return render(request, "update_car.html", {"car": car})

def admin_logout(request):
    logout(request)
    return redirect('/admin-login/')


# =========================
# BOOKING SYSTEM
# =========================

# Book Car
@login_required
def book_car(request, car_id):

    car = Car.objects.get(id=car_id)

    if request.method == "POST":

        phone = request.POST['phone']
        start = request.POST['start']
        end = request.POST['end']

        Booking.objects.create(
            user=request.user,
            car=car,
            phone=phone,
            start_date=start,
            end_date=end,
            status="Pending"
        )


        return redirect('/home/')

    return render(request, 'book_car.html', {'car': car})


# Booking History
@login_required
def booking_history(request):

    bookings = Booking.objects.filter(user=request.user)

    return render(request, 'booking_history.html', {'bookings': bookings})


# Cancel Booking
@login_required
def cancel_booking(request, booking_id):

    booking = Booking.objects.get(id=booking_id)

    car = booking.car
    car.status = "available"
    car.save()

    booking.delete()

    return redirect('/bookings/')


# =========================
# SUPPORT SYSTEM
# =========================

# Contact Admin
def contact_admin(request):

    if request.method == "POST":

        name = request.POST['name']
        email = request.POST['email']
        message = request.POST['message']

        SupportMessage.objects.create(
            user_name=name,
            email=email,
            message=message
        )

        return redirect('/home/')

    return render(request, "contact.html")


# =========================
# ADMIN LOGIN
# =========================

def admin_login(request):

    if request.method == "POST":

        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None and user.is_staff:
            login(request, user)
            return redirect('/admin-dashboard/')

        else:
            return render(request, "admin_login.html", {"error": "Only admin can login"})

    return render(request, "admin_login.html")


# =========================
# BOOKING APPROVAL
# =========================

def approve_booking(request, booking_id):

    booking = Booking.objects.get(id=booking_id)
    booking.status = "Approved"
    booking.save()
    car = booking.car
    car.status = "booked"
    car.save()

    return redirect('admin_dashboard')


def reject_booking(request, booking_id):

    booking = Booking.objects.get(id=booking_id)
    booking.status = "Rejected"
    booking.save()

    return redirect('admin_dashboard')