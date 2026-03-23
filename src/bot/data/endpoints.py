from dataclasses import dataclass

@dataclass
class DjangoEndpoints:
    # connect: str = "/api/telegram/connect"
    base_url: str = "http://127.0.0.1:8000"
    validate_token: str = "/api/telegram/validate-token/"
    update_profile: str = "/api/update-profile/"
    access_level: str = "/api/telegram/access-level/"
    
DJANGO_ENDPOINTS = DjangoEndpoints()


@dataclass
class ValidateEndpointData:
    token: str
    telegram_user_id: str
    telegram_first_name: str