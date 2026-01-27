"""
URL configuration for core project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from django.contrib import admin
from django.urls import path, include
from hotel.views import (
    HotelRoomCreateView,
    HotelRoomDeleteView,
    HotelRoomListView,
    BookingCreateView,
    BookingDeleteView,
    BookingListView,
)

urlpatterns = [
    path('admin/', admin.site.urls),

    # API endpoints для номеров отеля
    path('rooms/create/', HotelRoomCreateView.as_view(), name='room-create'),
    path('rooms/delete/', HotelRoomDeleteView.as_view(), name='room-delete'),
    path('rooms/list/', HotelRoomListView.as_view(), name='room-list'),

    # API endpoints для бронирований
    path('bookings/create/', BookingCreateView.as_view(), name='booking-create'),
    path('bookings/delete/', BookingDeleteView.as_view(), name='booking-delete'),
    path('bookings/list/', BookingListView.as_view(), name='booking-list'),
]