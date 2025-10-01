# ? bot engine
from bot_engine.data.Users import AccessLevel

# ? data
from bot_engine.data.Database import DB_ACTIONS, DB_DATA
from bot_engine.data.States import  BotStates

# ? current bot classes and settings
from bot_engine.database.TempStorage import STORAGE_VARIABLES
from bot_engine.languages.Locale import MessagePrefix
from bots.school_bot.config.BotButtons import BOT_BUTTONS
from bots.school_bot.config.BotCommands import ADMIN_COMMANDS
from bots.school_bot.handlers.BotHandlers import BotHandlers




class AdminHandlers(BotHandlers):
    """creates user dialogs"""

    def set_handlers(self, access_level=[AccessLevel.ADMIN, AccessLevel.SUPER_ADMIN]):
        pass
        # ? /ps
        self._SlashCommands.send_messages_with_db_data(
            command_name=ADMIN_COMMANDS.ps,
            access_level=access_level,
            messages=self._messages[ADMIN_COMMANDS.ps],
            db_data=DB_DATA.payment_stats,
        )

        # ? /us 
        self._SlashCommands.send_keyboard_with_message(
            slash_command_name=ADMIN_COMMANDS.us,
            access_level=access_level,
            
            messages=self._messages[ADMIN_COMMANDS.us],
            button_texts=self._button_texts[BOT_BUTTONS.days_of_the_week],
            
            next_state=BotStates.us_save_day_id,
        )
        self._SlashCommands.set_keyboard_listener(
            access_level=access_level,
            
            current_state=BotStates.us_save_day_id,
            next_state=BotStates.us_schedule_saved,
            
            db_action=DB_ACTIONS.update_schedule,
            next_step_message=self._messages[ADMIN_COMMANDS.us + "_new_schedule"],
        )
        self._SlashCommands.set_input_listener(
            access_level=access_level,
            
            current_state=BotStates.us_schedule_saved,
            
            db_action=DB_ACTIONS.update_schedule,
            db_success_message=self._messages[
                ADMIN_COMMANDS.us + MessagePrefix.success
            ],
            db_failed_message=self._messages[ADMIN_COMMANDS.us + MessagePrefix.failed],
        )
        
        
        # ? /cs 
        self._SlashCommands.send_keyboard_with_message(
            slash_command_name=ADMIN_COMMANDS.cs,
            access_level=access_level,
            
            messages=self._messages[ADMIN_COMMANDS.cs],
            button_texts=self._button_texts[BOT_BUTTONS.days_of_the_week],
            
            next_state=BotStates.cs_save_day_id,
        )
        self._SlashCommands.set_keyboard_listener(
            access_level=access_level,
            current_state=BotStates.cs_save_day_id,
            
            db_action=DB_ACTIONS.clean_schedule,
            db_success_message=self._messages[ADMIN_COMMANDS.cs + MessagePrefix.success],
            db_failed_message=self._messages[ADMIN_COMMANDS.cs + MessagePrefix.failed],
        )
