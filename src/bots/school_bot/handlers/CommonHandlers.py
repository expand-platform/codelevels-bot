from telebot import TeleBot
from telebot.types import (
    Message,
    InlineKeyboardMarkup,
    InlineKeyboardButton,
    CallbackQuery,
)

from api.api_clients import API_CLIENTS

# ? bot engine
from bot_engine.data.DB import DB_DATA
from bot_engine.data.Database import DATABASE_ACTIONS, MessagePosition
from bot_engine.handlers.Handlers import Handlers
from bot_engine.data.Users import AccessLevel
from bot_engine.data.Generator import *

# ? constants
from bots.school_bot.config.BotCommands import (
    ADMIN_COMMANDS,
    GUEST_COMMANDS,
    USER_COMMANDS,
)
from bots.school_bot.config.BotButtons import BOT_BUTTONS

# ? enums
from bots.school_bot.handlers.BotHandlers import BotHandlers


class CommonHandlers(BotHandlers):
    """creates dialogs for any access_level"""

    def set_handlers(
        self,
        access_level=[AccessLevel.USER, AccessLevel.ADMIN, AccessLevel.SUPER_ADMIN],
    ):

        # ? /start
        self._SlashCommands.send_messages_with_db_data(
            command_name=USER_COMMANDS.start,
            access_level=access_level,
            messages=self._messages[USER_COMMANDS.start],
            db_data=DB_DATA.first_name,
        )

        # ? /schedule
        self._SlashCommands.send_messages_with_db_data(  #! position db after message
            command_name=USER_COMMANDS.schedule,
            access_level=access_level,
            messages=self._messages[USER_COMMANDS.schedule],
            db_data=DB_DATA.schedule,
            database_message_position=MessagePosition.after
        )

        # ? /homework
        self._SlashCommands.send_messages(
            slash_command_name=USER_COMMANDS.homework,
            access_level=access_level,
            messages=self._messages[USER_COMMANDS.homework],
        )
        
        # ? /card 
        self._SlashCommands.send_messages(
            slash_command_name=USER_COMMANDS.card,
            access_level=access_level,
            messages=self._messages[USER_COMMANDS.card],
        )

        # ? /payment
        self._SlashCommands.send_messages_with_db_data(
            command_name=USER_COMMANDS.payment,
            access_level=access_level,
            messages=self._messages[USER_COMMANDS.payment],
            db_data=DB_DATA.payment,
        )

        # ? /version
        self._SlashCommands.send_messages_with_db_data(
            command_name=USER_COMMANDS.version,
            access_level=access_level,
            messages=self._messages[USER_COMMANDS.version],
            db_data=DB_DATA.versions,
        )

        #! План дальше: добавляем (возобновляем) команды /schedule, /payment для юзеров
        #! Затем: Возобновить добавление юзеров (initial users, проверить для Алисы/Марички)

        #! Затем возвращаем ключевые команды админа (/us, /nv)

        #! После - то, ради чего ишли - добавляем push_message

        # self._SlashCommands.send_messages_with_keyboard(
        #     slash_command_name=BOT_COMMANDS.start,
        #     button_texts=self._messages[BOT_COMMANDS.start],
        #     access_level=access_level,
        #     messages=self._messages[BOT_COMMANDS.start],
        #     reply_messages=self._button_texts[BOT_COMMANDS.start],
        #     database_action=DATABASE_ACTIONS.save_language,
        # )
