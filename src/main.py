#
# ? core
from bot.config.BotConfig import BOT_CONFIG
from engine.languages.Languages import Languages
from engine.bot.Bot import Bot

# ? engine customization
from bot.plugins.BotPlugins import MyBotPlugins
from bot.server.BotServer import BotServer

# ? languages
from bot.locales.en import EN_LOCALE

# ? handlers
from bot.handlers.BotHandlers import BotHandlers
from bot.handlers.UserHandlers import UserHandlers
from bot.handlers.AdminHandlers import AdminHandlers
from bot.handlers.CommonHandlers import CommonHandlers


# ? Core
languages = Languages(active_lang=BOT_CONFIG.default_language)
bot = Bot(languages=languages, bot_config=BOT_CONFIG)

# ? Plugins aka bot settings: db, slash commands, user dialogs
bot_plugins = MyBotPlugins(languages=languages, bot=bot)
bot_plugins.set_languages(locales=[EN_LOCALE], bot_language=BOT_CONFIG.default_language)
# bot_plugins.set_database()
bot_plugins.set_menu_commands()

# ? handlers
bot_handlers = BotHandlers(languages=languages, bot=bot, bot_config=BOT_CONFIG)
common_handlers = CommonHandlers(languages=languages, bot=bot, bot_config=BOT_CONFIG)
user_handlers = UserHandlers(languages=languages, bot=bot, bot_config=BOT_CONFIG)
admin_handlers = AdminHandlers(languages=languages, bot=bot, bot_config=BOT_CONFIG)

bot_plugins.set_handlers(common_handlers)
bot_plugins.set_handlers(user_handlers)
bot_plugins.set_handlers(admin_handlers)

# ? server
server = BotServer(bot=bot, bot_config=BOT_CONFIG)
server.run()
