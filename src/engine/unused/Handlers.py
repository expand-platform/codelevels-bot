from dataclasses import dataclass, field
from typing import Any, ClassVar, Optional

# ? telebot
from telebot import TeleBot
from telebot.types import Message

# ? config
from engine.config.BotConfig import BaseAppConfig

# ? data
from engine.data.Database import DB_DATA
from engine.data.Bot import *
from engine.users.Users import *
from engine.unused.Generator import *

# ? engine
from engine.bot.Bot import Bot
# # from engine.old.DatabaseMongo import DatabaseMongo
from engine.languages.Languages import Languages
from engine.handlers.HandlerHelpers import HandlerHelpers
from engine.handlers.SlashCommands import BaseSlashCommandHanlder
from engine.handlers.InlineKeyboard import InlineKeyboardHandlers

# ? api
# from engine.old.BinanceAPI import BinanceAPI
# from engine.plugins.datetime.Scheduler import Scheduler


@dataclass
class Handlers:
    """ready-to-use handlers solutions, logic and helpers"""

    # database: DatabaseMongo
    languages: Languages
    bot: Bot
    bot_config: BaseAppConfig

    # ? API clients
    # _api_clients: ClassVar[dict[str, BinanceAPI | Any]] = {}

    # ? private variables
    _bot: TeleBot = field(init=False)
    _messages: dict = field(init=False)
    _button_texts: dict = field(init=False)
    _SlashCommands: BaseSlashCommandHanlder = field(init=False)
    _InlineKeyboard: InlineKeyboardHandlers = field(
        init=False
    )  # ? им нужны хелперы тоже
    _Helpers: HandlerHelpers = field(init=False)
    # _scheduler: Scheduler = field(init=False)

    def __post_init__(self):
        self._bot = self.bot._bot
        self._messages = self.languages.get_messages()
        self._button_texts = self.languages.get_button_texts()

        # self._scheduler = Scheduler(
        #     bot=self.bot,
        #     # database=self.database,
        #     config=self.bot_config,
        #     languages=self.languages,
        # )

        self._Helpers = HandlerHelpers(
            _bot=self.bot,
            # _database=self.database,
            bot_config=self.bot_config,
            # scheduler=self._scheduler,
        )

        self._SlashCommands = BaseSlashCommandHanlder(
            bot=self.bot,
            languages=self.languages,
            # database=self.database,
            app_config=self.bot_config,
            # scheduler=self._scheduler,
        )
        self._InlineKeyboard = InlineKeyboardHandlers(
            bot=self.bot,
            languages=self.languages,
            # database=self.database,
            helpers=self._Helpers,
        )

    def set_handlers(self):
        """reusable method for creating handlers with specific access level"""
        pass

    # def add_api_client(self, client_name: str, client_api: BinanceAPI | Any):
    #     #! Продумать структуру подключения к разным API
    #     """sets API to work with"""
    #     self._api_clients[client_name] = client_api
    #     # print("🐍 self.api_clients", self._api_clients[client_name])
    #     print(f"🟢 API for {client_name} set!")
