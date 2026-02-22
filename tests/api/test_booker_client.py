import pytest
from api.restful_booker.client import RestfulBookerClient

@pytest.mark.api
def test_create_booking_with_service_client(config):
    """
    Test using service-level client.
    """

    client = RestfulBookerClient(config.api_base_url)

    booking_payload = {
        "firstname": "Alice",
        "lastname": "Test",
        "totalprice": 200,
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2025-02-01",
            "checkout": "2025-02-05"
        },
        "additionalneeds": "Lunch"
    }

    response = client.create_booking(booking_payload)

    assert response.status_code == 200

    data = response.json()

    print("\nCreated Booking:",data)

    assert "bookingid" in data
    assert data["booking"]["firstname"] == "Alice"
