import requests

class BaseAPIClient:
    def __init__(self,base_url:str):
        #store base url from config
        self.base_url = base_url

        # Create a session object
        self.session = requests.Session()

        print(f"\n [API CLIENT INITIALIZED] Base url:{self.base_url}")

    def get(self,endpoint:str):
        """
        Perform GET request using session
        """

        url = f"{self.base_url}{endpoint}"

        print("\n [API Call] GET:", url)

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

        response = self.session.post(url, json = json_data)


        print("[STATUS]:", response.status_code)

        return response
