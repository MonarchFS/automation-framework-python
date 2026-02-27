import pytest
from api.restful_booker.client import RestfulBookerClient
import logging
@pytest.mark.api
def test_get_all_bookings(config):
    """
    Verify GET /booking returns booking list.
    """
    logging.info("Running test_get_all_bookings")

    client = RestfulBookerClient(config.api_base_url)

    response = client.get_bookings()
    print("\n[GET BOOKINGS STATUS]:", response.status_code)

    assert response.status_code == 200

    data = response.json()

    # Basic validations
    assert isinstance(data, list)
    assert len(data) > 0