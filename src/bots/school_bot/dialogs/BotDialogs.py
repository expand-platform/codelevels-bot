from bots.school_bot.utils.Logger import Logger
from bots.school_bot.languages.Language import Language

from bots.school_bot.bot.Bot import Bot
from bots.school_bot.dialogs.DialogGenerator import DialogGenerator

from bots.school_bot.dialogs.AdminDialogs import AdminDialogs
from bots.school_bot.dialogs.UserDialogs import UserDialogs


class BotDialogs:
    def __init__(self):
        self.log = Logger().info
        self.dialog_generator = DialogGenerator()
   
        
    def enable_dialogs(self):
        #? Включаем команды и диалоги админа и пользователей 
        UserDialogs().set_user_dialogs()
        AdminDialogs().set_admin_dialogs()
    
        self.log('Все команды и диалоги подключены ✅')


