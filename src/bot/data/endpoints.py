from dataclasses import dataclass

@dataclass
class DjangoEndpoints:
    connect: str = "/api/telegram/connect"
    
DJANGO_ENDPOINTS = DjangoEndpoints()