import requests
import logging

logger = logging.getLogger(__name__) #__name__ is a built-in Python variable.
# #It contains the module (file) name. which will get the file name like base_api_client in logs like core.base.base_api_client | G

class BaseAPIClient:
    def __init__(self,base_url:str):
        #store base url from config
        self.base_url = base_url

        # Create a session object
        self.session = requests.Session()

        print(f"\n [API CLIENT INITIALIZED] Base url:{self.base_url}")
        logger.info(f"API Client initialized with base URL: {self.base_url}")

    def get(self,endpoint:str):
        """
        Perform GET request using session
        """

        url = f"{self.base_url}{endpoint}"

        print("\n [API Call] GET:", url)
        logger.info("GET request: %s", url)

        response = self.session.get(url)

        print("[STATUS]:", response.status_code)

        return response

    def post(self,endpoint:str, json_data:dict):
        """
        Perform GET request using session
        """

        url = f"{self.base_url}{endpoint}"
        print("\n [API CALL] POST:",url)
        print("[REQUEST BODY]:", json_data)
        logger.info("POST request: %s", url)
        logger.info("Request body: %s", json_data)

        response = self.session.post(url, json = json_data)


        print("[STATUS]:", response.status_code)

        return response
