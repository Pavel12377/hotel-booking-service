from rest_framework import serializers

from .models import Booking, Room


class RoomCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Room
        fields = ["description", "price"]


class RoomListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Room
        fields = ["id", "description", "price", "created_at"]


class BookingCreateSerializer(serializers.ModelSerializer):
    room_id = serializers.IntegerField(write_only=True)

    class Meta:
        model = Booking
        fields = ["room_id", "date_start", "date_end"]

    def validate(self, attrs):
        # DRF сам проверит формат YYYY-MM-DD и валидность даты
        room_id = attrs.get("room_id")
        if not Room.objects.filter(id=room_id).exists():
            raise serializers.ValidationError({"room_id": "Room not found"})
        return attrs

    def create(self, validated_data):
        room_id = validated_data.pop("room_id")
        validated_data["room_id"] = room_id
        return super().create(validated_data)


class BookingListSerializer(serializers.ModelSerializer):
    booking_id = serializers.IntegerField(source="id")

    class Meta:
        model = Booking
        fields = ["booking_id", "date_start", "date_end"]
