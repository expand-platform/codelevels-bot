# from engine.languages.Languages import Languages
# # from engine.bot.Bot import Bot
# from bot.bot import bot

# from bot.plugins.BotPlugins import MyAppLifecycle
# from bot.server.BotServer import BotServer


# from bot.handlers.BotHandlers import BotHandlers
# from bot.handlers.UserHandlers import UserHandlers
# from bot.handlers.AdminHandlers import AdminHandlers
# from bot.handlers.CommonHandlers import CommonHandlers


from bot.app.App import App
from bot.app.AppConfig import APP_CONFIG

# ? core
from bot.bot.Bot import bot
from bot.languages.Languages import languages
from bot.languages.en import EN_LOCALE

from bot.api.DjangoAPI import django_api
from bot.app.AppConfig import APP_CONFIG


# ? Set up application lifecycle
app = App(bot=bot, languages=languages, app_config=APP_CONFIG, api_client=django_api)

# ? configure app behavior
app.set_languages(locales=[EN_LOCALE], bot_language=APP_CONFIG.default_language)
app.set_menu_commands()
app.set_handlers()
app.run_server()

# ? Core
# languages = Languages(active_lang=APP_CONFIG.default_language)
# bot = Bot(languages=languages, bot_config=APP_CONFIG)

# # ? Plugins aka bot settings: db, slash commands, user dialogs
# bot_plugins = MyAppLifecycle(languages=languages, bot=bot)
# bot_plugins.set_languages(locales=[EN_LOCALE], bot_language=APP_CONFIG.default_language)
# # bot_plugins.set_database()
# bot_plugins.set_menu_commands()

# # ? handlers
# bot_handlers = BotHandlers(languages=languages, bot=bot, bot_config=APP_CONFIG)
# common_handlers = CommonHandlers(languages=languages, bot=bot, bot_config=APP_CONFIG)
# user_handlers = UserHandlers(languages=languages, bot=bot, bot_config=APP_CONFIG)
# admin_handlers = AdminHandlers(languages=languages, bot=bot, bot_config=APP_CONFIG)

# bot_plugins.set_handlers(common_handlers)
# bot_plugins.set_handlers(user_handlers)
# bot_plugins.set_handlers(admin_handlers)

# # ? server
# server = BotServer(bot=bot, bot_config=APP_CONFIG)
# server.run()
