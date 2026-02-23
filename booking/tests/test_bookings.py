import pytest
from rest_framework.test import APIClient

from booking.models import Booking, Room


@pytest.mark.django_db
def test_create_booking():
    client = APIClient()

    room = Room.objects.create(description="A", price=10)

    response = client.post(
        "/bookings/create",
        {"room_id": room.id, "date_start": "2024-01-01", "date_end": "2024-01-02"},
    )

    assert response.status_code == 200
    assert Booking.objects.count() == 1
