#
#? core
from bot.config.BotConfig import BOT_CONFIG
from engine.languages.Languages import Languages
from engine.database.Database import Database
from engine.bot.Bot import Bot

#? engine customization
from bot.plugins.BotPlugins import MyBotPlugins
from bot.server.BotServer import BotServer

#? languages
from bot.locales.ua import UA_LOCALE
from bot.locales.ru import RU_LOCALE 

#? plugins
from bot.handlers.BotHandlers import BotHandlers
from bot.handlers.UserHandlers import UserHandlers
from bot.handlers.AdminHandlers import AdminHandlers
from bot.handlers.CommonHandlers import CommonHandlers


#? Core 
languages = Languages(active_lang=BOT_CONFIG.default_language)
db = Database(BOT_CONFIG.database_token, BOT_CONFIG.database_name, BOT_CONFIG.super_admin_id, BOT_CONFIG.admin_ids)
bot = Bot(db, languages)

#? Plugins aka bot settings: db, slash commands, user dialogs
bot_plugins = MyBotPlugins(languages=languages, db=db, bot=bot)
bot_plugins.set_languages(locales=[UA_LOCALE, RU_LOCALE], bot_language=BOT_CONFIG.default_language)
bot_plugins.set_database()
bot_plugins.set_menu_commands()

#? handlers
bot_handlers = BotHandlers(db, languages, bot)
common_handlers = CommonHandlers(db, languages, bot)
user_handlers = UserHandlers(db, languages, bot)
admin_handlers = AdminHandlers(db, languages, bot)

bot_plugins.set_handlers(common_handlers)
bot_plugins.set_handlers(user_handlers)
bot_plugins.set_handlers(admin_handlers)

#? server
server = BotServer(bot=bot)
server.run()
