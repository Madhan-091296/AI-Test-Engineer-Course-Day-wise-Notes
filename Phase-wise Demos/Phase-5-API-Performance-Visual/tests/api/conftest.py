"""API fixtures: client, token, fresh booking per test with cleanup (Day 27)."""
import os

import pytest

from api.booking_client import BookingClient


@pytest.fixture(scope="session")
def client():
    return BookingClient(os.getenv("BOOKER_URL", "https://restful-booker.herokuapp.com"))


@pytest.fixture(scope="session")
def token(client):
    # demo credentials published in the API docs; real projects read them from environment variables
    response = client.auth(os.getenv("BOOKER_USER", "admin"), os.getenv("BOOKER_PASS", "password123"))
    return response.json()["token"]


@pytest.fixture
def booking_data():
    return {
        "firstname": "Asha", "lastname": "Rao", "totalprice": 1500, "depositpaid": True,
        "bookingdates": {"checkin": "2027-01-10", "checkout": "2027-01-12"},
        "additionalneeds": "Breakfast",
    }


@pytest.fixture
def booking_id(client, token, booking_data):
    """Create a booking for this test only, and delete it afterwards: tests stay independent."""
    new_id = client.create(booking_data).json()["bookingid"]
    yield new_id
    client.delete(new_id, token)
