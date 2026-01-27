from rest_framework import serializers
from .models import HotelRoom, Booking
from datetime import date


class HotelRoomSerializer(serializers.ModelSerializer):
    """
    Сериализатор для номера отеля
    """
    room_id = serializers.IntegerField(source='id', read_only=True)

    class Meta:
        model = HotelRoom
        fields = ['room_id', 'description', 'price_per_night', 'created_at']


class BookingSerializer(serializers.ModelSerializer):
    """
    Сериализатор для бронирования
    """
    booking_id = serializers.IntegerField(source='id', read_only=True)
    room_id = serializers.IntegerField(write_only=True)

    class Meta:
        model = Booking
        fields = ['booking_id', 'room_id', 'date_start', 'date_end']

    def validate_date_start(self, value):
        if value < date.today():
            raise serializers.ValidationError(
                "Нельзя бронировать на прошедшие даты"
            )
        return value

    def validate(self, data):
        if data['date_start'] >= data['date_end']:
            raise serializers.ValidationError({
                'date_end': 'Дата окончания должна быть позже даты начала'
            })
        return data

    def create(self, validated_data):
        room_id = validated_data.pop('room_id')
        try:
            room = HotelRoom.objects.get(id=room_id)
        except HotelRoom.DoesNotExist:
            raise serializers.ValidationError({
                'room_id': 'Номер отеля не существует'
            })

        booking = Booking.objects.create(
            room=room,
            **validated_data
        )
        return booking


class BookingListSerializer(serializers.ModelSerializer):
    """
    Сериализатор для списка бронирований
    """
    booking_id = serializers.IntegerField(source='id')

    class Meta:
        model = Booking
        fields = ['booking_id', 'date_start', 'date_end']