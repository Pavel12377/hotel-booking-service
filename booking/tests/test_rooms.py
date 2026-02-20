import pytest
from rest_framework.test import APIClient

from booking.models import Room


@pytest.mark.django_db
def test_create_room():
    client = APIClient()

    response = client.post("/rooms/create", {"description": "Test room", "price": 100})

    assert response.status_code == 200
    assert Room.objects.count() == 1
