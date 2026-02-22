from core.base.base_api_client import BaseAPIClient

class RestfulBookerClient(BaseAPIClient):
    """
    Service-specific client for Restful Booker.

    WHY:
    - Keeps endpoint paths in one place
    - Tests become readable
    - Easy to maintain if API changes
    """
    def __init__(self,base_url:str):
        super().__init__(base_url)

    def get_bookings(self):
        """
        GET /booking
        """
        return self.get("/booking")

    def get_booking(self, booking_id: int):
        """
        GET /booking/{id}
        """
        return self.get(f"/booking/{booking_id}")

    def create_booking(self,booking_data:dict):
        """
        POST /booking
        """
        return self.post("/booking",json_data=booking_data)

