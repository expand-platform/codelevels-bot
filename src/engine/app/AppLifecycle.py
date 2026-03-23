from dataclasses import dataclass
from typing import Optional, Any

from engine.languages.Locale import Locale
from engine.languages.Languages import Languages
from engine.bot.Bot import Bot

from abc import ABC, abstractmethod


@dataclass
class AbstractApp(ABC):
    """
    Bot lifecycle manager.
    You can customize the bot's logic by overriding these methods
    """
    bot: Bot
    languages: Languages

    @abstractmethod
    def set_languages(self, locales: list[Locale], bot_language: str):
        """sets active language and manage locales"""
        # for locale in locales:
        #     self.languages.add_locale(locale)

        # self.languages.set_active_language(bot_language)
        # print(f"🌐 {bot_language } language set!")
        pass
    
    @abstractmethod
    def set_menu_commands(self):
        """Sets bot menu commands"""
        # menu_commands = self.languages.get_menu_commands()

        # self.bot._bot.set_my_commands([])
        # self.bot._bot.set_my_commands(commands=menu_commands)
        # print("🔉 Slash commands set!")
        pass

    @abstractmethod
    def set_handlers(self):
        """Prepares user and admin dialogs"""
        pass
    
    @abstractmethod
    def run_server(self):
        """Runs the server"""
        pass

    def set_database(self):
        """Sets up database"""
        pass

    #! Create list of constants of supported API clients
    def set_api_clients(self, client_name: str, client: Any):
        """sets API client"""
        pass

    def set_extra_settings(self):
        """Put your extra configuration here"""
        pass
