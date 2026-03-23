from dataclasses import dataclass

@dataclass
class UserInputPOSTRequestData:
    user_input: str
    telegram_user_id: str
    telegram_first_name: str