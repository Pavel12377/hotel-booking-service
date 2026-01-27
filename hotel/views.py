from django.shortcuts import render

from rest_framework import status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from django.db.models import Q
from .models import HotelRoom, Booking
from .serializers import (
    HotelRoomSerializer,
    BookingSerializer,
    BookingListSerializer
)


class HotelRoomCreateView(APIView):
    """
    Хендлер для добавления номера отеля
    POST /rooms/create/
    """
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = HotelRoomSerializer(data=request.data)
        if serializer.is_valid():
            room = serializer.save()
            return Response(
                {"room_id": room.id},
                status=status.HTTP_201_CREATED
            )
        return Response(
            {"error": serializer.errors},
            status=status.HTTP_400_BAD_REQUEST
        )


class HotelRoomDeleteView(APIView):
    """
    Хендлер для удаления номера отеля
    POST /rooms/delete/
    """
    permission_classes = [AllowAny]

    def post(self, request):
        room_id = request.data.get('room_id')

        if not room_id:
            return Response(
                {"error": "room_id is required"},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            room = HotelRoom.objects.get(id=room_id)
            room.delete()
            return Response(
                {"success": f"Room #{room_id} deleted"},
                status=status.HTTP_200_OK
            )
        except HotelRoom.DoesNotExist:
            return Response(
                {"error": f"Room #{room_id} not found"},
                status=status.HTTP_404_NOT_FOUND
            )


class HotelRoomListView(APIView):
    """
    Хендлер для получения списка номеров отеля
    GET /rooms/list/
    """
    permission_classes = [AllowAny]

    def get(self, request):
        # Получаем параметры сортировки
        sort_by = request.query_params.get('sort_by', 'created_at')
        order = request.query_params.get('order', 'desc')

        # Валидация параметров сортировки
        valid_sort_fields = ['price_per_night', 'created_at']
        if sort_by not in valid_sort_fields:
            sort_by = 'created_at'

        valid_orders = ['asc', 'desc']
        if order not in valid_orders:
            order = 'desc'

        # Определяем направление сортировки
        if order == 'desc':
            sort_by = f'-{sort_by}'

        # Получаем и сортируем номера
        rooms = HotelRoom.objects.all().order_by(sort_by)

        serializer = HotelRoomSerializer(rooms, many=True)
        return Response(serializer.data)


class BookingCreateView(APIView):
    """
    Хендлер для добавления брони
    POST /bookings/create/
    """
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = BookingSerializer(data=request.data)
        if serializer.is_valid():
            booking = serializer.save()
            return Response(
                {"booking_id": booking.id},
                status=status.HTTP_201_CREATED
            )
        return Response(
            {"error": serializer.errors},
            status=status.HTTP_400_BAD_REQUEST
        )


class BookingDeleteView(APIView):
    """
    Хендлер для удаления брони
    POST /bookings/delete/
    """
    permission_classes = [AllowAny]

    def post(self, request):
        booking_id = request.data.get('booking_id')

        if not booking_id:
            return Response(
                {"error": "booking_id is required"},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            booking = Booking.objects.get(id=booking_id)
            booking.delete()
            return Response(
                {"success": f"Booking #{booking_id} deleted"},
                status=status.HTTP_200_OK
            )
        except Booking.DoesNotExist:
            return Response(
                {"error": f"Booking #{booking_id} not found"},
                status=status.HTTP_404_NOT_FOUND
            )


class BookingListView(APIView):
    """
    Хендлер для получения списка броней номера отеля
    GET /bookings/list/
    """
    permission_classes = [AllowAny]

    def get(self, request):
        room_id = request.query_params.get('room_id')

        if not room_id:
            return Response(
                {"error": "room_id is required"},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            bookings = Booking.objects.filter(room_id=room_id).order_by('date_start')
        except ValueError:
            return Response(
                {"error": "Invalid room_id format"},
                status=status.HTTP_400_BAD_REQUEST
            )

        serializer = BookingListSerializer(bookings, many=True)
        return Response(serializer.data)
