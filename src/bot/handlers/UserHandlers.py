from telebot import TeleBot
from telebot.types import (
    Message,
    InlineKeyboardMarkup,
    InlineKeyboardButton,
    CallbackQuery,
)

#? bot engine
from engine.handlers.Handlers import Handlers
from engine.unused.Users import AccessLevel
from engine.data.Generator import *

#? constants
from bot.config.BotCommands import BOT_COMMANDS
from bot.config.BotButtons import BOT_BUTTONS

#? enums
from bot.handlers.BotHandlers import BotHandlers


class UserHandlers(BotHandlers):
    """ creates user dialogs """

    def set_handlers(self, access_level=[AccessLevel.USER]):
        #? /start
        pass

        



        
      

       