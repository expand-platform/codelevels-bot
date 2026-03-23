import requests
from dataclasses import dataclass
from abc import ABC, abstractmethod


@dataclass
class AbstractAPI(ABC):
    """abstract class for API clients"""
    base_url: str
    
    def send_get_request(self, endpoint_url: str, params: dict[str, str]) -> dict[str, str]:
        """base method for sending any GET request and getting response"""
        try:
            if endpoint_url:
                print(f"Sending GET request to {self.base_url}{endpoint_url} with params: {params}")
                response = requests.get(f"{self.base_url}{endpoint_url}", params=params, timeout=10)
                response.raise_for_status()
                
                print(f"Received response: {response.status_code} - {response.text} - {response.json()}")
                
                return (
                    response.json()
                    if "application/json" in response.headers.get("Content-Type", "")
                    else response.json()
                )
            else:
                raise ValueError("Endpoint URL is not defined or invalid.")
        except requests.RequestException as e:
            return {"error": str(e)}

    def send_post_request(self, endpoint_url: str, data: dict[str, str]) -> dict[str, str]:
        """base method for sending any POST request and getting response"""
        try:
            if endpoint_url:
                print(f"Sending POST request to {self.base_url}{endpoint_url} with data: {data}")
                response = requests.post(f"{self.base_url}{endpoint_url}", json=data, timeout=10)
                try:
                    response.raise_for_status()
                except requests.HTTPError:
                    # Try to extract error from response JSON if possible
                    try:
                        error_json = response.json()
                        error_msg = error_json.get("error") or error_json
                        return {"error": error_msg}
                    except Exception:
                        return {"error": response.text}
                print(f"Received response: {response.status_code} - {response.text} - {response.json()}")
                return (
                    response.json()
                    if "application/json" in response.headers.get("Content-Type", "")
                    else response.json()
                )
            else:
                raise ValueError("Endpoint URL is not defined or invalid.")
        except requests.RequestException as e:
            return {"error": str(e)}
        
    def select_method(self, method_name: str):
        if method_name == "GET":
            return self.send_get_request
        elif method_name == "POST":
            return self.send_post_request
        
    def get_access_level(self, telegram_user_id: int, endpoint_url: str = "/api/telegram/access-level/") -> str:
        """
        Sends a GET request to retrieve the access level for a given Telegram user ID.
        Returns the access level as a string (e.g., 'user', 'admin', 'visitor'), or 'unknown' if not found.
        """
        params = {"telegram_user_id": str(telegram_user_id)}
        response = self.send_get_request(endpoint_url, params)
        if "access_level" in response:
            return response["access_level"]
        return "visitor"
        

        