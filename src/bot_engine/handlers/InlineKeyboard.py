from dataclasses import dataclass, field

#? telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

#? data and configs
from bot_engine.data.Users import USER_ACTIONS, ACCESS_LEVEL

#? engine
from bot_engine.bot.Bot import Bot
from bot_engine.database.Database import Database
from bot_engine.languages.Languages import Languages
from bot_engine.handlers.HandlerHelpers import HandlerHelpers


@dataclass
class InlineKeyboardHandlers:
    database: Database
    languages: Languages
    bot: Bot
    helpers: HandlerHelpers
    
    buttons_in_row: int = 2
    
    _keyboard: InlineKeyboardMarkup = field(default=InlineKeyboardMarkup(row_width=buttons_in_row), init=False) 

    
    def create_keyboard_from_text(self, button_texts: list[str], callback_prefix: str) -> InlineKeyboardMarkup:
        """ creates two inline buttons """
        # clear keyboard first
        keyboard = InlineKeyboardMarkup(keyboard=[])
        
        for text in button_texts:
            button = InlineKeyboardButton(text=text, callback_data=callback_prefix + "-" + text)
            keyboard.add(button)
        
        
        return keyboard
    
    
    def create_dynamic_keyboard(self, button_texts: list[str]):
        """ creates keyboard from database data etc """
        pass
    
