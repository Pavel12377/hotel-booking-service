from django.db import transaction
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Booking, Room
from .serializers import (
    BookingCreateSerializer,
    BookingListSerializer,
    RoomCreateSerializer,
    RoomListSerializer,
)


class RoomsCreate(APIView):
    def post(self, request):
        ser = RoomCreateSerializer(data=request.data)
        if not ser.is_valid():
            return Response({"error": ser.errors}, status=status.HTTP_400_BAD_REQUEST)
        room = ser.save()
        return Response({"room_id": room.id}, status=status.HTTP_200_OK)


class RoomsDelete(APIView):
    def delete(self, request):
        room_id = request.query_params.get("room_id")
        if not room_id:
            return Response({"error": "room_id is required"}, status=400)

        try:
            room_id_int = int(room_id)
        except ValueError:
            return Response({"error": "room_id must be an integer"}, status=400)

        room = Room.objects.filter(id=room_id_int).first()
        if not room:
            return Response({"error": "Room not found"}, status=404)

        room.delete()  # каскадно удалит брони
        return Response({"status": "deleted"}, status=200)


class RoomsList(APIView):
    def get(self, request):
        sort_by = request.query_params.get("sort_by", "created_at")
        order = request.query_params.get("order", "asc")

        if sort_by not in ("price", "created_at"):
            return Response({"error": "sort_by must be price or created_at"}, status=400)
        if order not in ("asc", "desc"):
            return Response({"error": "order must be asc or desc"}, status=400)

        field = sort_by if order == "asc" else f"-{sort_by}"
        rooms = Room.objects.all().order_by(field)
        return Response(RoomListSerializer(rooms, many=True).data, status=200)


class BookingsCreate(APIView):
    def post(self, request):
        ser = BookingCreateSerializer(data=request.data)
        if not ser.is_valid():
            return Response({"error": ser.errors}, status=status.HTTP_400_BAD_REQUEST)

        with transaction.atomic():
            booking = ser.save()

        return Response({"booking_id": booking.id}, status=200)


class BookingsDelete(APIView):
    def delete(self, request):
        booking_id = request.query_params.get("booking_id")
        if not booking_id:
            return Response({"error": "booking_id is required"}, status=400)

        try:
            booking_id_int = int(booking_id)
        except ValueError:
            return Response({"error": "booking_id must be an integer"}, status=400)

        b = Booking.objects.filter(id=booking_id_int).first()
        if not b:
            return Response({"error": "Booking not found"}, status=404)

        b.delete()
        return Response({"status": "deleted"}, status=200)


class BookingsList(APIView):
    def get(self, request):
        room_id = request.query_params.get("room_id")
        if not room_id:
            return Response({"error": "room_id is required"}, status=400)

        try:
            room_id_int = int(room_id)
        except ValueError:
            return Response({"error": "room_id must be an integer"}, status=400)

        if not Room.objects.filter(id=room_id_int).exists():
            return Response({"error": "Room not found"}, status=404)

        bookings = Booking.objects.filter(room_id=room_id_int).order_by("date_start")
        return Response(BookingListSerializer(bookings, many=True).data, status=200)
