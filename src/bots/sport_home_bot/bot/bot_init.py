from dotenv import load_dotenv
from os import environ

#? constants
from data.constants import ENVIRONMENT

#? components
from apscheduler.schedulers.background import BackgroundScheduler
from bots.sport_home_bot.parser.zelart_parser import PrestaShopScraper

#? bot engine
from bots.sport_home_bot.bot.Handlers import Handlers
from bots.sport_home_bot.bot.Bot import Bot
from bots.sport_home_bot.bot.helpers import HandlerHelpers
from bots.sport_home_bot.database.mongodb import Database



def start_bot():
    """ initializes core modules """
    print(f"✅ Bot launched!") 
    load_dotenv()
    environment = environ["ENVIRONMENT"]

    db = Database()
    bot = Bot(db)

    #? scheduler
    scheduler = BackgroundScheduler()
    hour, minute = db.get_parse_time()
    scheduler.start()
    
    #? Parser
    zelart_parser = PrestaShopScraper(bot=bot, database=db)

    #? helpers
    helpers = HandlerHelpers(bot=bot._bot, database=db, scheduler=scheduler, parser=zelart_parser)
    helpers.schedule_parse_time(hour=hour, minute=minute) 

    #? handlers
    handlers = Handlers(bot=bot._bot, database=db, helpers=helpers, scheduler=scheduler, parser=zelart_parser)
    handlers.setup_command_handlers()

    #? start bot
    if environment == ENVIRONMENT.development:
        print("⚙️  Bot is running in development mode")
        bot._bot.infinity_polling(restart_on_change=True)
    
    elif environment == ENVIRONMENT.production:
        print("🌐  Bot is running in production mode")
        bot._bot.infinity_polling()

    else:
        raise Exception("❌ Set ENVIRONMENT in .env file!")
