from django.contrib import admin
from .models import Car, Booking, SupportMessage

admin.site.register(Car)
admin.site.register(Booking)
admin.site.register(SupportMessage)