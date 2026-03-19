from telebot import TeleBot
from telebot.types import (
    Message,
    InlineKeyboardMarkup,
    InlineKeyboardButton,
    CallbackQuery,
)

from engine.api.ApiClients import API_CLIENTS

# ? bot engine
from engine.handlers.Handlers import Handlers
from engine.data.Generator import *
from engine.unused.Users import AccessLevel
from engine.data.Database import DB_DATA

# ? constants
from bot.config.BotCommands import BOT_COMMANDS
from bot.config.BotButtons import BOT_BUTTONS

# ? enums
from bot.handlers.BotHandlers import BotHandlers

#! Статистика по юзерам:

# ? Общая
#! 1. Всего пользователей в боте:

# ? 7 дней
#! 1. Регистраций за неделю:
#! 2. Активных за неделю:

# ? 28 дней
#! 1. Регистраций за месяц:
#! 2. Активных за месяц:


class AdminHandlers(BotHandlers):
    """creates user dialogs"""

    def set_handlers(
        self,
        access_level=[AccessLevel.SUPER_ADMIN],
    ):
        pass
        # self._SlashCommands.send_messages_with_db_data(
        #     command_name=BOT_COMMANDS.stats,
        #     access_level=access_level,
        #     messages=self._messages[BOT_COMMANDS.stats],
        #     db_data=DB_DATA.users_stats,
        # )
