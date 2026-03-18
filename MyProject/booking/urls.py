from django.urls import path, include
from . import views

urlpatterns = [

    path('', views.landing_page, name='landing'),

    path('home/', views.home, name='home'),

    path('login/', views.user_login, name='login'),

    path('admin-login/', views.admin_login, name='admin_login'),

    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),

    path('signup/', views.signup, name='signup'),

    path('book/<int:car_id>/', views.book_car, name='book_car'),

    path('bookings/', views.booking_history, name='booking_history'),

    path('cancel_booking/<int:booking_id>/', views.cancel_booking, name='cancel_booking'),

    path('contact/', views.contact_admin, name='contact_admin'),

    path('approve/<int:booking_id>/', views.approve_booking, name='approve_booking'),

    path('reject/<int:booking_id>/', views.reject_booking, name='reject_booking'),

    path('add-car/', views.add_car, name='add_car'),

    path('update-car/<int:car_id>/', views.update_car, name='update_car'),

    path('admin-logout/', views.admin_logout, name='admin_logout'),


]