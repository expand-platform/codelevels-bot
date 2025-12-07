from dataclasses import dataclass, field
from typing import Any, ClassVar, Optional

# ? telebot
from telebot import TeleBot
from telebot.types import Message

# ? config
from bot_engine.config.BotConfig import BotConfig

# ? data
from bot_engine.data.Database import DB_DATA
from bot_engine.data.Bot import *
from bot_engine.data.Users import *
from bot_engine.data.Generator import *

# ? engine
from bot_engine.bot.Bot import Bot
from bot_engine.database.Database import Database
from bot_engine.languages.Languages import Languages
from bot_engine.handlers.HandlerHelpers import HandlerHelpers
from bot_engine.handlers.SlashCommands import SlashCommandHanlders
from bot_engine.handlers.InlineKeyboard import InlineKeyboardHandlers

# ? api
from bot_engine.api.BinanceAPI import BinanceAPI
from bot_engine.plugins.datetime.Scheduler import Scheduler


@dataclass
class Handlers:
    """ready-to-use handlers solutions, logic and helpers"""

    database: Database
    languages: Languages
    bot: Bot
    bot_config: BotConfig

    # ? API clients
    _api_clients: ClassVar[dict[str, BinanceAPI | Any]] = {}

    # ? private variables
    _bot: TeleBot = field(init=False)
    _messages: dict = field(init=False)
    _button_texts: dict = field(init=False)
    _SlashCommands: SlashCommandHanlders = field(init=False)
    _InlineKeyboard: InlineKeyboardHandlers = field(
        init=False
    )  # ? им нужны хелперы тоже
    _Helpers: HandlerHelpers = field(init=False)
    _scheduler: Scheduler = field(init=False)

    def __post_init__(self):
        self._bot = self.bot._bot
        self._messages = self.languages.get_messages()
        self._button_texts = self.languages.get_button_texts()

        self._scheduler = Scheduler(
            bot=self.bot,
            database=self.database,
            config=self.bot_config,
            languages=self.languages,
        )

        self._Helpers = HandlerHelpers(
            _bot=self.bot,
            _database=self.database,
            bot_config=self.bot_config,
            scheduler=self._scheduler,
        )

        self._SlashCommands = SlashCommandHanlders(
            bot=self.bot,
            languages=self.languages,
            database=self.database,
            bot_config=self.bot_config,
            scheduler=self._scheduler,
        )
        self._InlineKeyboard = InlineKeyboardHandlers(
            bot=self.bot,
            languages=self.languages,
            database=self.database,
            helpers=self._Helpers,
        )

    def set_handlers(self):
        """reusable method for creating handlers with specific access level"""
        pass

    def add_api_client(self, client_name: str, client_api: BinanceAPI | Any):
        #! Продумать структуру подключения к разным API
        """sets API to work with"""
        self._api_clients[client_name] = client_api
        # print("🐍 self.api_clients", self._api_clients[client_name])
        print(f"🟢 API for {client_name} set!")
