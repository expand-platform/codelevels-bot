from dataclasses import dataclass, field
from typing import Any, Callable, ClassVar, Optional, Union

from telebot import TeleBot
from telebot.types import (
    Message,
    InlineKeyboardMarkup,
    InlineKeyboardButton,
    CallbackQuery,
)
from telebot.states.sync.context import StateContext

from binance import Client

# ? bot engine
from engine.api.BinanceAPI import BinanceAPI
from engine.bot.Bot import Bot
from engine.handlers.Handlers import Handlers
from engine.users.User import NewUser
from engine.database.MongoDB import MongoDB
from engine.bot.Bot import Bot
from engine.database.Cache import Cache
from engine.database.Database import Database
from engine.languages.Languages import Languages

# ? const / enums
from engine.data.Bot import *
from engine.data.Users import *
from engine.data.Generator import *

#? own
from engine.config.BotConfig import BOT_CONFIG
from bot.config.BotCommands import BOT_COMMANDS



@dataclass
class BotHandlers(Handlers):
    """ custom handlers using Handler logic """
    pass