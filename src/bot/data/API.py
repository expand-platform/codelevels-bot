from dataclasses import dataclass

@dataclass
class APIMethods:
    GET: str = "GET"
    POST: str = "POST"
    
API_METHODS = APIMethods()