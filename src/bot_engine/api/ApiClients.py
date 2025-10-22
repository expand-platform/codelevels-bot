from dataclasses import field, dataclass
from typing import Any, Optional


@dataclass
class APIClient:
    token: str
    secret: Optional[str]


@dataclass
class APIClients:
    Binance: str = "Binance"

API_CLIENTS = APIClients()

