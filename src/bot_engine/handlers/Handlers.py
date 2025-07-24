from dataclasses import dataclass, field
from typing import Any, ClassVar, Optional

from telebot import TeleBot
from telebot.types import Message

# ? bot engine
from api.BinanceAPI import BinanceAPI
from bot_engine.bot.Bot import Bot
from bot_engine.database.Database import Database
from bot_engine.languages.Languages import Languages
from bot_engine.handlers.HandlerHelpers import HandlerHelpers
from bot_engine.data.DB import DB_DATA

# ? const / enums
from bot_engine.data.Bot import *
from bot_engine.data.Users import *
from bot_engine.data.Generator import *

# ? own
from bot_engine.config.BotConfig import BOT_CONFIG


@dataclass
class Handlers:
    """ready-to-use handlers solutions, logic and helpers"""
    database: Database
    languages: Languages
    bot: Bot

    # ? API clients
    _api_clients: ClassVar[dict[str, BinanceAPI | Any]] = {}

    # ? private variables
    _bot: TeleBot = field(init=False)
    _messages: dict = field(init=False)
    _buttons: dict = field(init=False)
    _Helpers: HandlerHelpers = field(init=False)


    def __post_init__(self):
        self._bot = self.bot._bot
        self._messages = self.languages.get_messages()
        self._buttons = self.languages.get_button_texts()

        self._Helpers = HandlerHelpers(_bot=self.bot, _database=self.database)


    def set_handlers(self):
        """reusable method for creating handlers with specific access level"""
        pass


    def add_api_client(self, client_name: str, client_api: BinanceAPI | Any):
        """sets API to work with"""
        self._api_clients[client_name] = client_api
        print("🐍 self.api_clients", self._api_clients[client_name])
        print(f"🟢 API for {client_name} set!")


    def simple_slash_command(
        self,
        messages: str | list[str],
        command: str,
        access_level: list[str] = [
            AccessLevel.USER,
            AccessLevel.ADMIN,
            AccessLevel.SUPER_ADMIN,
        ],
        link_preview_disabled: bool = False, 
    ):
        """ simple slash command with text """
        @self._bot.message_handler(commands=[command], access_level=access_level)
        def handle_start(message: Message):
            self.bot._send_message(chat_id=message.chat.id, messages=messages, link_preview_disabled=link_preview_disabled)
            
            if message.chat.id != BOT_CONFIG.super_admin_id:  
                notification = "{first_name} @{username} перешёл в /{slash_command}"
                self._Helpers.notify_super_admin(
                    message=notification,
                    format_variables={
                        "first_name": message.from_user.first_name,
                        "username": message.from_user.username,
                        "slash_command": command,
                    },
                )
                if message.chat.id not in BOT_CONFIG.admin_ids:
                    self._Helpers.save_action(message=message, value=f"/{command}")
            
            self.database.update_user_profile(message)
    
    def slash_command_with_db_data(
        self,
        messages: str | list[str],
        command: str,
        access_level: list[str] = [
            AccessLevel.USER,
            AccessLevel.ADMIN,
            AccessLevel.SUPER_ADMIN,
        ],
        link_preview_disabled: bool = False, 
        
        db_data: str = "", #? requested data
    ):
        """ simple slash command with text """
        @self._bot.message_handler(commands=[command], access_level=access_level)
        def handle_start(message: Message):
            collected_data = self._Helpers.get_data_from_db(requested_data=db_data)
            self.bot._send_message(chat_id=message.chat.id, messages=messages, format_variables=collected_data, link_preview_disabled=link_preview_disabled)
            
            if message.chat.id != BOT_CONFIG.super_admin_id:  
                notification = "{first_name} @{username} перешёл в /{slash_command}"
                self._Helpers.notify_super_admin(
                    message=notification,
                    format_variables={
                        "first_name": message.from_user.first_name,
                        "username": message.from_user.username,
                        "slash_command": command,
                    },
                )
                if message.chat.id not in BOT_CONFIG.admin_ids:
                    self._Helpers.save_action(message=message, value=f"/{command}")
            
            self.database.update_user_profile(message)
            

    

    def slash_command_reply(
        self,
        message: Message,
        command_name: str,
        access_level: list[AccessLevel] | AccessLevel,
        database_action: Optional[str] = None,
        api_action: Optional[str] = None,
    ):
        """creates simple message reply for a /slash command using api / database data [optional]"""
        pass
