from typing import Union, TYPE_CHECKING
from telebot.custom_filters import AdvancedCustomFilter
from telebot.types import Message, CallbackQuery

#? bot engine
# from engine.users.Users import AccessLevel

from engine.api.API import AbstractAPI

class BaseAccessLevelFilter(AdvancedCustomFilter):
    key = "access_level"

    def __init__(self, api_client: AbstractAPI):
        self.api_client = api_client
        # self.languages = languages

    def check(self, message: Union[Message, CallbackQuery], access_level: list[str]) -> bool:
        # print("🐍 AccessLevelFilter check called with access_level: ", access_level)
        print("message.chat.id (send_messages - SlashCommandHelpers)", message.chat.id)
        
        # Determine the Telegram user ID
        if hasattr(message, "from_user"):
            telegram_user_id = message.from_user.id
        elif hasattr(message, "message") and hasattr(message.message, "from_user"):
            telegram_user_id = message.message.from_user.id
        else:
            return False

        # Query the access level from the API
        user_access_level = self.api_client.get_access_level(telegram_user_id)
        print("🐍 Filters.py user_access_level: ",user_access_level)

        # Optionally, set language here if needed
        # if self.languages and hasattr(message, "from_user"):
        #     self.languages.set_active_language(...)

        # Check if user's access level is allowed
        access_level_values = [level for level in access_level]
        return user_access_level in access_level_values


