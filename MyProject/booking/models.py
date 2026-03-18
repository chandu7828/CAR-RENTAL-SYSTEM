from django.db import models
from django.contrib.auth.models import User


class Car(models.Model):
    car_name = models.CharField(max_length=100)
    brand = models.CharField(max_length=100)
    price_per_day = models.DecimalField(max_digits=10, decimal_places=2)
    fuel_type = models.CharField(max_length=50)
    seats = models.IntegerField()
    image = models.ImageField(upload_to='cars/', null=True, blank=True)

    STATUS_CHOICES = (
        ('available', 'Available'),
        ('booked', 'Booked'),
        ('not_available', 'Not Available'),
    )

    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='available')


    def __str__(self):
        return self.car_name


class Booking(models.Model):

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    car = models.ForeignKey(Car, on_delete=models.CASCADE)
    phone = models.CharField(max_length=15)
    start_date = models.DateField()
    end_date = models.DateField()

    status = models.CharField(
        max_length=20,
        choices=[
            ('Pending', 'Pending'),
            ('Approved', 'Approved'),
            ('Rejected', 'Rejected')
        ],
        default='Pending'
    )

    def __str__(self):
        return f"{self.user.username} - {self.car.car_name}"


class SupportMessage(models.Model):

    user_name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.user_name