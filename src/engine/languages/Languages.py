from typing import Optional
from dataclasses import dataclass, field

from telebot.types import BotCommand

from engine.languages.Locale import Locale
from bot.app.AppConfig import APP_CONFIG


@dataclass
class Languages:
    """ set active language, make language switch """
    active_lang: str
    
    _languages: list[str] = field(default_factory=list)
    _messages: dict[str, dict[str, str]] = field(default_factory=dict)
    _button_texts: dict[str, dict[str, list[str]]] = field(default_factory=dict)
    _menu_commands: dict[str, list[BotCommand]] = field(default_factory=dict)


    def add_locale(self, locale: Locale):
        """ adds new language [Locale object] to languages """
        new_language = locale.language_name
        self._languages.append(new_language)
        self._messages[new_language] = locale.messages 
        self._button_texts[new_language] = locale.button_texts 
        self._menu_commands[new_language] = locale.menu_commands

        print(f"🔷 {new_language} is added to languages!")


    def set_active_language(self, new_language_name: str):
        """ sets a new active language used for retrieving texts """
        self.active_lang = new_language_name


    def get_messages(self, user_language: Optional[str] = None) -> dict[str, str]:
        """ get message texts """
        active_language = user_language or self.active_lang
        # print("get_messages() active lang: ", active_language)
        return self._messages[active_language]
    

    def get_button_texts(self, user_language: Optional[str] = None) -> dict[str, list[str]]:
        """ get button texts """
        active_language = user_language or self.active_lang
        return self._button_texts[active_language]
    
    def get_menu_commands(self, user_language: Optional[str] = None) -> list[BotCommand]:
        """ get button texts """
        active_language = user_language or self.active_lang
        return self._menu_commands[active_language]
    
languages = Languages(active_lang=APP_CONFIG.default_language)