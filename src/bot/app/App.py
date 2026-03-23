from dataclasses import dataclass

# ? core
from engine.app.AppLifecycle import AbstractApp
from engine.languages.Locale import Locale
from engine.languages.Languages import Languages

from bot.bot.Bot import Bot
from bot.server.BotServer import AppServer

# ? data
from bot.app.AppConfig import APP_CONFIG, AppConfig

from bot.api.DjangoAPI import DjangoAPI, django_api

from bot.handlers import TextInputListener
from bot.handlers.SlashCommandHandler import SlashCommandHandler
from bot.handlers.CommonHandlers import CommonHandlers
from bot.handlers.TextInputListener import TextInputListener


@dataclass
class App(AbstractApp):
    bot: Bot
    languages: Languages
    app_config: AppConfig
    api_client: DjangoAPI

    def set_languages(self, locales: list[Locale], bot_language: str):
        """sets active language and manage locales"""
        for locale in locales:
            self.languages.add_locale(locale)

        self.languages.set_active_language(bot_language)
        print(f"🌐 {bot_language } language set!")

    def set_menu_commands(self):
        """Sets bot menu commands based on active language"""
        menu_commands = self.languages.get_menu_commands()

        self.bot._bot.set_my_commands([])
        self.bot._bot.set_my_commands(commands=menu_commands)
        print("🔉 Slash commands set!")

    def set_handlers(self):
        SlashCommands = SlashCommandHandler(
            bot=self.bot,
            languages=self.languages,
            app_config=self.app_config,
            api_client=django_api,
        )

        InputListener = TextInputListener(bot=self.bot, api_client=django_api)

        common_handlers = CommonHandlers(
            bot=self.bot,
            languages=self.languages,
            app_config=APP_CONFIG,
            api_client=django_api,
            InputListener=InputListener,
            SlashCommands=SlashCommands,
        )

        common_handlers.set_handlers()
        print(f"🟢 Bot handlers set!")
        pass

    def run_server(self):
        """runs fastapi server to listen for updates from Telegram"""
        server = AppServer(bot=self.bot, app_config=APP_CONFIG)
        server.run()
