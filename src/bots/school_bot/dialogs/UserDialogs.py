from bots.school_bot.utils.Logger import Logger
from bots.school_bot.languages.Language import Language

from bots.school_bot.dialogs.DialogGenerator import DialogGenerator
from bots.school_bot.bot.Bot import Bot


class UserDialogs:
    def __init__(self):
        self.log = Logger().info
        
        self.bot = Bot()
        
        self.dialog_generator = DialogGenerator()
        self.messages = Language().messages
        
        
    def set_user_dialogs(self):
        #* Guests
        #? /start
        self.dialog_generator.set_command(
            command_name="start",
            access_level=["guest"],
            
            set_slash_command=True,
            
            formatted_messages=[self.messages["guest_welcome"]],
            formatted_variables=["user.real_name"],
        )
        
        
        #* Students 
        #? /start 
        self.dialog_generator.set_command(
            command_name="start",
            access_level=["student", "admin"], 
            
            set_slash_command=True,
            
            bot_after_message=self.messages["start"],

            formatted_messages=[self.messages["welcome_greeting"]],
            formatted_variables=["user.real_name"],
        )
        

        #? /schedule 
        self.dialog_generator.make_dialog(
            access_level=["student", "admin"],
            
            handler_type="command",
            command_name="schedule",
            
            active_state=None,
            next_state=None,
            
            bot_before_message="",

            database_activation_position="after_messages",
            database_method_name="schedule.show_schedule",

            bot_after_message=self.messages["schedule"]["zoom_link"]
        )
        #? /schedule 
        self.dialog_generator.make_dialog(
            access_level=["student", "admin"],
            
            handler_type="command",
            command_name="hometask",
            
            bot_before_message=self.messages["hometask"],
        )
        
        
        #? /card 
        self.dialog_generator.set_command(
            command_name="card",
            access_level=["student", "admin"], 
            
            bot_before_multiple_messages=self.messages["payment"]["details"],
        )
       
        
        #? /payment 
        self.dialog_generator.set_command(
            command_name="payment",
            access_level=["student"], 
            
            formatted_messages=[self.messages["payment"]["amount"], self.messages["payment"]["status"]],
            formatted_variables=["user.amount", "user.payment_status"],

            bot_after_message=self.messages["payment"]["see_cards"]
        )
        
        
        #? /lessons
        self.dialog_generator.set_command(
            command_name="lessons",
            access_level=["student"], 
            
            formatted_messages=[self.messages["lessons_left"]],
            formatted_variables=["user.lessons_left"],
        )
        
        #? /done
        self.dialog_generator.set_command(
            command_name="done",
            access_level=["student"], 
            
            database_method_name="update_lessons",
            database_activation_position="after_messages",
        )
        
        #? /version
        self.dialog_generator.set_command(
            command_name="version",
            access_level=["student", "admin"], 
            
            bot_after_message=self.messages["version_intro"],
            
            database_activation_position="after_messages",
            database_method_name="get_latest_versions_info",
        )
        
        
        self.log(f"Команды и диалоги пользователей включены 🎬")
        
        
        