from dataclasses import dataclass, field
from typing import Optional
from datetime import datetime, timedelta
from telebot import TeleBot
from telebot.types import Message

#? bot_engine
from bot_engine.bot.Bot import Bot
from bot_engine.database.Database import Database
from bot_engine.data.Actions import UserAction
from bot_engine.data.DB import DB_DATA
from bot_engine.data.Users import USER_ACTIONS, USER_INFO


@dataclass
class HandlerHelpers:
    _bot: Bot
    _database: Database

    def format_message(
        self, message: str, format_variables: dict[str, str | int]
    ) -> str:

        if isinstance(message, list):
            message = "".join(message)

        format_variables = self.make_safe_variables(format_variables)
        return message.format_map(format_variables)
    

    def make_safe_variables(self, format_variables: dict[str, str | int] ) -> dict[str, str | int]:
        for key, value in format_variables.items():
            if value and "_" in value:
                format_variables[key] = value.replace("_", "\\_")

        return format_variables


    def notify_super_admin(
        self, message: str, format_variables: dict[str, str | int]
    ) -> None:
        super_admin_notification = self.format_message(
            message=message,
            format_variables=format_variables,
        )
        self._bot.tell_super_admin(messages=[super_admin_notification])

    def save_action(self, message: Message, interaction_type: str = USER_ACTIONS.SLASH_COMMAND, value: Optional[str] = None):
        user_action = UserAction(
            user_id=message.from_user.id,
            chat_id=message.chat.id,
            first_name=message.from_user.first_name,
            username=message.from_user.username,
            
            interaction_type=interaction_type,
            value=value
        )
        self._database.save_action(user_action)
        
    def get_data_from_db(self, requested_data: str = "stats"):
        """ gets data from DB using DB_DATA schema """
        collected_data = []
        
        """ returns specific data from DB """
        if requested_data == DB_DATA.stats:
            users_count = self._database._database.count(collection_name="users")
            print("🐍 get_data_from_db ~ users_count",users_count)
            
            #? Считаем к-во юзеров по last_seen и по joined 7 days ago
            week_ago = (datetime.now() - timedelta(days=7)).strftime("%A, %d.%m.%Y %H:%M:%S")
            month_ago = (datetime.now() - timedelta(days=28)).strftime("%A, %d.%m.%Y %H:%M:%S")

            print("🐍 get_data_from_db ~ seven_days_ago",week_ago)
            print("🐍 get_data_from_db ~ month_ago",month_ago)
            
            new_users_last_week = self._database._database.count(collection_name="users", count_filter={ USER_INFO.joined: { "$gte": week_ago } })
            new_users_last_month = self._database._database.count(collection_name="users", count_filter={ USER_INFO.joined: { "$gte": month_ago } })
            print("🐍 get_data_from_db ~ new_users",new_users_last_week)
            print("🐍 get_data_from_db ~ new_users",new_users_last_month)
            
            active_users_last_week = self._database._database.count(collection_name="users", count_filter={ USER_INFO.last_seen: { "$gte": week_ago } })
            active_users_last_month = self._database._database.count(collection_name="users", count_filter={ USER_INFO.last_seen: { "$gte": month_ago } })
            print("🐍 get_data_from_db ~ new_users",active_users_last_week)
            print("🐍 get_data_from_db ~ new_users",active_users_last_month)
            
            collected_data.append({
                DB_DATA.users_count: users_count,
                
                #? 7 days
                DB_DATA.new_users_last_week: new_users_last_week,
                DB_DATA.active_users_last_week: active_users_last_week,
            
                #? 28 days
                DB_DATA.new_users_last_month: new_users_last_month,
                DB_DATA.active_users_last_month: active_users_last_month,
            })
            
        
        return collected_data