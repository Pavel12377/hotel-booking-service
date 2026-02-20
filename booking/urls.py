from django.urls import path

from .views import BookingsCreate, BookingsDelete, BookingsList, RoomsCreate, RoomsDelete, RoomsList

urlpatterns = [
    path("rooms/create", RoomsCreate.as_view()),
    path("rooms/delete", RoomsDelete.as_view()),
    path("rooms/list", RoomsList.as_view()),
    path("bookings/create", BookingsCreate.as_view()),
    path("bookings/delete", BookingsDelete.as_view()),
    path("bookings/list", BookingsList.as_view()),
]
