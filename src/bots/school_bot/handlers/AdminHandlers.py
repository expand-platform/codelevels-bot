from telebot import TeleBot

#? bot engine
from bot_engine.handlers.Handlers import Handlers
from bot_engine.data.Users import AccessLevel
from bot_engine.data.Generator import *

#? data
from bot_engine.data.DB import DB_DATA
from bots.school_bot.config.BotCommands import ADMIN_COMMANDS
from bots.platform_bot.handlers.BotHandlers import BotHandlers


class AdminHandlers(BotHandlers):
    """ creates user dialogs """

    def set_handlers(self, access_level=[AccessLevel.ADMIN, AccessLevel.SUPER_ADMIN]):
        pass
        #? /ps 
        self._SlashCommands.send_messages_with_db_data(
            command_name=ADMIN_COMMANDS.ps,
            access_level=access_level,
            messages=self._messages[ADMIN_COMMANDS.ps],
            db_data=DB_DATA.payment_stats,
        )

        
        



        
      

       