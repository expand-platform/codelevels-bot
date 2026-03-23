from dataclasses import dataclass, field
from typing import Optional

from telebot.states import State
from telebot.types import Message

from engine.users.Users import AccessLevel
from bot.languages.Languages import Languages

from bot.app.AppConfig import AppConfig
from bot.data.API import API_METHODS
from bot.handlers.SlashCommandHandler import SlashCommandHandler
from bot.handlers.TextInputListener import TextInputListener

from bot.bot.Bot import Bot
from bot.data.States import BOT_STATES
from bot.config.BotCommands import BOT_COMMANDS, BOT_MESSAGES


from bot.api.DjangoAPI import DjangoAPI
from bot.data.endpoints import DJANGO_ENDPOINTS


@dataclass
class CommonHandlers:
    """creates dialogs for any access_level"""

    bot: Bot
    languages: Languages
    app_config: AppConfig

    api_client: DjangoAPI

    SlashCommands: SlashCommandHandler
    InputListener: TextInputListener
    _messages: dict = field(init=False)

    def __post_init__(self):
        self._messages = self.languages.get_messages()

    def set_handlers(
        self,
        access_level=[
            AccessLevel.VISITOR,
            AccessLevel.USER,
            AccessLevel.ADMIN,
            AccessLevel.SUPER_ADMIN,
        ],
    ):

        # ? /start
        self.SlashCommands.send_messages(
            access_level=access_level,
            slash_command_name=BOT_COMMANDS.start,
            messages=self._messages[BOT_MESSAGES.start_token],
            next_state=BOT_STATES.listen_for_token_input,
            error_messages=self._messages[BOT_MESSAGES.start_already_authenticated],
        )

        self.InputListener.set_input_listener(
            access_level=access_level,
            current_state=BOT_STATES.listen_for_token_input,
            next_state=None,
            api_method=API_METHODS.POST,
            api_endpoint_url=DJANGO_ENDPOINTS.validate_token,
            success_messages=self._messages[BOT_MESSAGES.start_token_success],
            error_messages=self._messages[BOT_MESSAGES.start_token_error],
        )
        
    
    