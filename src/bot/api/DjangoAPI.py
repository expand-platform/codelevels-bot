from engine.api.API import AbstractAPI
from dataclasses import dataclass

from bot.data.endpoints import DJANGO_ENDPOINTS

@dataclass
class DjangoAPI(AbstractAPI):
    base_url = DJANGO_ENDPOINTS.base_url
    
    def get_access_level(self, telegram_user_id: int, endpoint_url: str = DJANGO_ENDPOINTS.access_level) -> str:
        """
        Sends a GET request to retrieve the access level for a given Telegram user ID.
        Returns the access level as a string (e.g., 'user', 'admin', 'visitor'), or 'unknown' if not found.
        """
        params = {"telegram_user_id": str(telegram_user_id)}
        response = self.send_get_request(endpoint_url, params)
        if "access_level" in response:
            return response["access_level"]
        return "visitor"


django_api = DjangoAPI(base_url=DJANGO_ENDPOINTS.base_url)
