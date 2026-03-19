from typing import Union, TYPE_CHECKING
from telebot.custom_filters import AdvancedCustomFilter
from telebot.types import Message, CallbackQuery

#? bot engine
from engine.unused.Users import *

# ? engine types
if TYPE_CHECKING:
    # # # from engine.old.DatabaseMongo import DatabaseMongo
    from engine.languages.Languages import Languages

#! У этого бота не будет своей DB, нужно определять access_level по-другому

class AccessLevelFilter(AdvancedCustomFilter):
    key = "access_level"

    def __init__(self, languages: "Languages"):
        # self.database = db
        self.languages = languages


    def check(self, message: Union[Message, CallbackQuery], access_level: list[AccessLevel]):
        # print(f"🔍 Filters (check)")
        active_user = None

        #? inline keyboard reply filters bot itself
        # if not hasattr(message, "chat"):
        #     # print("⚠ Filters: using keyboard")
        #     message = message.message
        #     # active_user = self.database.get_active_user(message)
        # else: 
        #     # active_user = self.database.get_active_user(message)

        # user_access_level = active_user.access_level

        #? Смена языка пользователя
        self.languages.set_active_language(active_user.language)

        access_level_values = [level for level in access_level]
        return user_access_level in access_level_values


