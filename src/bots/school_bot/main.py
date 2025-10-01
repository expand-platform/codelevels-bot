# ? configs
from bots.school_bot.config.BotConfig import BOT_CONFIG

# ? bot engine
from bot_engine.bot.Bot import Bot
from bot_engine.languages.Languages import Languages
from bot_engine.database.Database import Database

# ? engine customization
from bots.school_bot.plugins.BotPlugins import MyBotPlugins
from bots.school_bot.server.BotServer import BotServer

#? languages
from bots.school_bot.locales.ua import UA_LOCALE
from bots.school_bot.locales.ru import RU_LOCALE 

#? plugins
from bots.school_bot.handlers.BotHandlers import BotHandlers
from bots.school_bot.handlers.CommonHandlers import CommonHandlers
from bots.school_bot.handlers.GuestHandlers import GuestHandlers
from bots.school_bot.handlers.UserHandlers import UserHandlers
from bots.school_bot.handlers.AdminHandlers import AdminHandlers

from bot_engine.plugins.datetime.Scheduler import Scheduler


#? core
languages = Languages(BOT_CONFIG.default_language)
db = Database(
    BOT_CONFIG.database_token, 
    BOT_CONFIG.database_name, 
    BOT_CONFIG.super_admin_id, 
    BOT_CONFIG.admin_ids,
    BOT_CONFIG,
    # BOT_CONFIG.user_ids
)
bot = Bot(db, languages, BOT_CONFIG)

#? plugins
#! А если scheduler должен быть доступен и в Database?
scheduler = Scheduler(bot, db, BOT_CONFIG, languages)


#? configuration
bot_plugins = MyBotPlugins(languages=languages, db=db, bot=bot)
bot_plugins.set_languages(locales=[UA_LOCALE, RU_LOCALE], bot_language=BOT_CONFIG.default_language)
bot_plugins.set_database()
bot_plugins.set_menu_commands()

# ? handlers
bot_handlers = BotHandlers(db, languages, bot, BOT_CONFIG)
common_handlers = CommonHandlers(db, languages, bot, BOT_CONFIG)
guest_handlers = GuestHandlers(db, languages, bot, BOT_CONFIG)
user_handlers = UserHandlers(db, languages, bot, BOT_CONFIG)
admin_handlers = AdminHandlers(db, languages, bot, BOT_CONFIG)

#? set handler 
bot_plugins.set_handlers(common_handlers)
bot_plugins.set_handlers(guest_handlers)
bot_plugins.set_handlers(user_handlers)
bot_plugins.set_handlers(admin_handlers)

server = BotServer(bot=bot, bot_config=BOT_CONFIG)
server.run()

