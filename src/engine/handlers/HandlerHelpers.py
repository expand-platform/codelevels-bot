from dataclasses import dataclass, field, fields
from typing import Any, Optional
from datetime import datetime, timedelta
from random import choices
from string import ascii_lowercase

# ? telebot
from telebot.types import Message
from telebot.states.sync.context import StateContext

# ? data
from engine.config.BotConfig import BaseBotConfig
from engine.data.Actions import UserAction
from engine.data.Database import (
    DB_COLLECTIONS,
    DB_DATA,
    DB_ACTIONS,
    DB_RESULT,
    ReturnDBFormat,
    ReturnDBFormatScheme,
    ScheduleScheme,
)
from engine.unused.Users import USER_ACTIONS, USER_INFO, AccessLevel
from engine.users.User import Student
# from bots.school_bot.users.types import StudentScheme

# ? components
from engine.bot.Bot import Bot
# # from engine.old.DatabaseMongo import DatabaseMongo
# from engine.plugins.datetime.Scheduler import Scheduler
# from engine.old.TempStorage import TempStorage, TEMP_STORAGE, STORAGE_VARIABLES



@dataclass
class HandlerHelpers:
    _bot: Bot
    # _database: DatabaseMongo
    bot_config: BaseBotConfig
    # scheduler: Scheduler
    
    # _storage: TempStorage = field(init=False)
    
    # def __post_init__(self):
        # self._storage = TEMP_STORAGE

    def format_message(
        self, message: str, format_variables: dict[str, str | int]
    ) -> str:

        if isinstance(message, list):
            message = "".join(message)

        format_variables = self.safe_underscores(format_variables)
        return message.format_map(format_variables)

    def safe_underscores(
        self, format_variables: dict[str, str | int]
    ) -> dict[str, str | int]:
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

    def save_action(
        self,
        message: Message,
        interaction_type: str = USER_ACTIONS.SLASH_COMMAND,
        value: Optional[str] = None,
    ):
        user_action = UserAction(
            user_id=message.from_user.id,
            chat_id=message.chat.id,
            first_name=message.from_user.first_name,
            username=message.from_user.username,
            interaction_type=interaction_type,
            value=value,
        )
        # self._database.save_action(user_action)

    def record_action(self, message: Message, slash_command_name: str):
        if message.chat.id != self.bot_config.super_admin_id:
            notification = "{first_name} @{username} перешёл в /{slash_command}"
            self.notify_super_admin(
                message=notification,
                format_variables={
                    "first_name": message.from_user.first_name,
                    "username": message.from_user.username,
                    "slash_command": slash_command_name,
                },
            )
            if message.chat.id not in self.bot_config.admin_ids:
                self.save_action(message=message, value=f"/{slash_command_name}")

        # self._database.update_user_profile(message)

    def get_data_from_db(
        self, message: Optional[Message] = None, requested_data: str = "stats"
    ) -> ReturnDBFormat:
        #! Нужно добавить опции для выбора данных о юзере (мне нужен first_name, к примеру)
        """Gets data from DB using DB_DATA schema"""
        # ? /start user.first_name
        if requested_data == DB_DATA.first_name:
            return ReturnDBFormat(
                messages=None,
                data=message.from_user.first_name
            )

        # ? /schedule
        if requested_data == DB_DATA.schedule:
            messages = self.scheduler._helpers.create_schedule_messages()

            return ReturnDBFormat(
                messages=messages,
                data=None
            )

        # ? /payment (for students)
        if requested_data == DB_DATA.payment:
            active_user = self._database.get_active_user(message)
            # print("🐍 active_user (payment for users)",active_user)
            payment_status_text = "👀 Ты ещё не оплатил(а)"

            if active_user.payment_status:
                payment_status_text = "✅ Ты уже оплатил(а)"

            return ReturnDBFormat(
                messages=None,
                data=[
                    active_user.payment_amount,
                    payment_status_text,
                ]
            )
        
        #? /payment (admin)
        if requested_data == DB_DATA.user_payment_status:
            # users = self._database.get_users()
            # print("🐍 get_data_from_db ~ users",users)
            
            payment_status_texts = []
            user_ids = [user.user_id for user in users if user.access_level == AccessLevel.USER]
            
            for user in users:
                # print("🐍  user",user)
                if user.access_level == AccessLevel.USER:
                    status_sign = "✅" if user.payment_status else "❌"
                    user_payment_status_text = f"{status_sign} {user.real_name} {user.payment_amount}"
                    payment_status_texts.append(user_payment_status_text)
            
            return ReturnDBFormat(
                messages=None,
                data=[user_ids, payment_status_texts],
            )

        # ? /version
        if requested_data == DB_DATA.versions:
            # active_user = self._database.get_active_user(message)
            # messages = self._database.versions_manager.get_latest_versions()

            return ReturnDBFormat(
                messages=messages,
                data=None
            )

        # ? /ps
        if requested_data == DB_DATA.payment_stats:
            # users = self._database.get_users()
            paid_amount = unpaid_amount = 0

            for user in users:
                if user.access_level == AccessLevel.USER:
                    if user.payment_status:
                        paid_amount += user.payment_amount
                    else:
                        unpaid_amount += user.payment_amount

            return ReturnDBFormat(
                messages=None,
                data=[paid_amount, unpaid_amount]
            )
        
        #? /uu
        if requested_data == DB_DATA.user_list:
            # users = self._database._database.get_users()
            # print("🐍 get_data_from_db ~ users",users)
        
            real_names = [user[StudentScheme.real_name] for user in users if user[StudentScheme.real_name]]
            user_ids = [user[StudentScheme.user_id] for user in users if user[StudentScheme.real_name]]
            # print("🐍 real_names",real_names)
            
            return ReturnDBFormat(
                messages=None,
                data=[user_ids, real_names]
            )
            
        #? /uu
        if requested_data == DB_DATA.user_properties:
            # users = self._database._database.get_users()
            # print("🐍 get_data_from_db ~ users",users)
        
            properties = [f.name for f in fields(StudentScheme)]
            # print("🐍 props",properties)
            
            return ReturnDBFormat(
                messages=None,
                data=properties
            )
        

        # ? /usage_stats
        # if requested_data == DB_DATA.users_stats:
        #     # users_count = self._database._database.count(collection_name="users")

        #     week_ago = datetime.now() - timedelta(days=7)
        #     month_ago = datetime.now() - timedelta(days=28)
        #     quarter_ago = datetime.now() - timedelta(days=90)

            # Подсчёт новых пользователей
            # new_users_last_week = self._database._database.count(
            #     collection_name="users",
            #     count_filter={USER_INFO.joined: {"$gte": week_ago}},
            # )
            # new_users_last_month = self._database._database.count(
            #     collection_name="users",
            #     count_filter={USER_INFO.joined: {"$gte": month_ago}},
            # )
            # new_users_last_quarter = self._database._database.count(
            #     collection_name="users",
            #     count_filter={USER_INFO.joined: {"$gte": quarter_ago}},
            # )

            # Подсчёт активных пользователей
            # active_users_last_week = self._database._database.count(
            #     collection_name="users",
            #     count_filter={
            #         "$and": [
            #             {USER_INFO.last_seen: {"$gte": week_ago}},
            #             {
            #                 "$expr": {
            #                     "$ne": [
            #                         f"${USER_INFO.last_seen}",
            #                         f"${USER_INFO.joined}",
            #                     ]
            #                 }
            #             },
            #         ]
            #     },
            # )

            # active_users_last_month = self._database._database.count(
            #     collection_name="users",
            #     count_filter={
            #         "$and": [
            #             {USER_INFO.last_seen: {"$gte": week_ago}},
            #             {
            #                 "$expr": {
            #                     "$ne": [
            #                         f"${USER_INFO.last_seen}",
            #                         f"${USER_INFO.joined}",
            #                     ]
            #                 }
            #             },
            #         ]
            #     },
            # )
            # # active_users_last_quarter = self._database._database.count(
            #     collection_name="users",
            #     count_filter={
            #         "$and": [
            #             {USER_INFO.last_seen: {"$gte": week_ago}},
            #             {
            #                 "$expr": {
            #                     "$ne": [
            #                         f"${USER_INFO.last_seen}",
            #                         f"${USER_INFO.joined}",
            #                     ]
            #                 }
            #             },
            #         ]
            #     },
            # )

            # """ bot creation date """
            # first_user_joined_date = self.get_bot_creation_date()

            # return ReturnDBFormat(
            #     messages=None,
            #     data=[
            #         {
            #             DB_DATA.users_count: users_count,
            #             DB_DATA.new_users_last_week: new_users_last_week,
            #             DB_DATA.new_users_last_month: new_users_last_month,
            #             DB_DATA.new_users_last_quarter: new_users_last_quarter,
            #             DB_DATA.active_users_last_week: active_users_last_week,
            #             DB_DATA.active_users_last_month: active_users_last_month,
            #             DB_DATA.active_users_last_quarter: active_users_last_quarter,
            #             DB_DATA.first_user_joined_date: first_user_joined_date,
            #         }
            #     ]
            # )
            

    def perform_db_action(self, user_id: int, db_action: str) -> int:
        """ gets data from storage, saves it or modifies it into db """
        pass
    
    # if db_action == DB_ACTIONS.update_schedule:
    #         day_id = self._storage.get_value(user_id=user_id, key=STORAGE_VARIABLES.day_id)
    #         new_schedule_text = self._storage.get_value(user_id=user_id, key=STORAGE_VARIABLES.new_schedule_text)

    #         find_key = ScheduleScheme.id
    #         update_key = ScheduleScheme.lessons

            # update_result = self._database.update_one(
            #     collection_name=DB_COLLECTIONS.schedule,
            #     find_key=find_key,
            #     find_value=day_id,
            #     update_key=update_key,
            #     update_value=new_schedule_text,
            # )

            # if update_result:
            #     print("Schedule updated, modified_count:", update_result.modified_count)
            
            # return update_result.modified_count
                
        #? /cs
        # if db_action == DB_ACTIONS.clean_schedule:
        #     day_id = self._storage.get_value(user_id=user_id, key=STORAGE_VARIABLES.day_id)
            
        #     find_key = ScheduleScheme.id
        #     update_key = ScheduleScheme.lessons
            
        #     # update_result = self._database.update_one(
        #         collection_name=DB_COLLECTIONS.schedule,
        #         find_key=find_key,
        #         find_value=day_id,
        #         update_key=update_key,
        #         update_value="",
        #     )
        #     # print("🐍 update_result: ", update_result)
            
        #     if update_result:
        #         print("Schedule updated, modified_count:", update_result.modified_count)
            
        #     return update_result.modified_count
        
        #? /uu
        # if db_action == DB_ACTIONS.update_user:
        #     user_id_to_change = int(self._storage.get_value(user_id=user_id, key=STORAGE_VARIABLES.user_id))
        #     user_property_name = self._storage.get_value(user_id=user_id, key=STORAGE_VARIABLES.user_property_name)
        #     user_property_value = self._storage.get_value(user_id=user_id, key=STORAGE_VARIABLES.user_property_value)
            
        #     if user_property_name == StudentScheme.payment_amount or user_property_name == StudentScheme.payment_status:
        #         user_property_value = int(user_property_value)
            
        #     find_key = StudentScheme.user_id
        #     update_key = user_property_name

        #     # update_result = self._database.update_one(
        #         collection_name=DB_COLLECTIONS.users,
        #         find_key=find_key,
        #         find_value=user_id_to_change,
        #         update_key=update_key,
        #         update_value=user_property_value,
        #     )

        #     if update_result:
        #         print("🟢 User updated, modified_count:", update_result.modified_count)
        #         # self._database._cache.update_user(user_id=user_id_to_change, key=user_property_name, value=user_property_value)
            
        #     return update_result.modified_count
        
        # #? /payment (admin)
        # if db_action == DB_ACTIONS.update_payment_status:
        #     user_id_to_change = int(self._storage.get_value(user_id=user_id, key=STORAGE_VARIABLES.user_id))

            
        #     find_key = StudentScheme.user_id
        #     update_key = StudentScheme.payment_status
        #     # user = self._database.find_one(key=find_key, value=user_id_to_change)
        #     reverse_value = 1 if user[StudentScheme.payment_status] == 0 else 0

        #     # update_result = self._database.update_one(
        #         collection_name=DB_COLLECTIONS.users,
        #         find_key=find_key,
        #         find_value=user_id_to_change,
        #         update_key=update_key,
        #         update_value=reverse_value,
        #     )

        #     if update_result:
        #         print("🟢 Payment updated, users affected:", update_result.modified_count)
        #         # self._database._cache.update_user(user_id=user_id_to_change, key=update_key, value=reverse_value)
            
        #     return update_result.modified_count


    """ KEYBOARD CALLBACKS """
    def generate_callback_prefix(
        self, handler_type: str = USER_ACTIONS.INLINE_KEYBOARD, prefix_length: int = 4
    ) -> str:
        """create a random string for inline buttons callback prefix like [gwghsg]-*"""
        return "".join(choices(ascii_lowercase, k=prefix_length))

    def get_callback_prefix_from_slash_command(self, slash_command: str):
        return slash_command.removeprefix("/")

    def get_id_from_button(self, callack_data: str, split_operator: str = "-") -> int:
        strings_array = callack_data.split(split_operator)
        length = len(strings_array)

        return int(callack_data.split(split_operator)[length - 1])
    
    def get_value_from_button(self, callack_data: str, split_operator: str = "-") -> str:
        return callack_data.split(split_operator)[1]

    """ state """
    
    # def choose_state_variable(self, db_action: str):
    #     if db_action == DB_ACTIONS.update_schedule:
    #         return STATE_VARIABLES.
    

    def save_to_state(
        self, state: StateContext, state_variable: str, value: list[int|str|bool]
    ) -> None:
        if state_variable == STATE_VARIABLES.day_id:
            state.add_data(**{STATE_VARIABLES.day_id: value})

    def get_state_data(self, state: StateContext, state_variable_name: str):
        with state.data() as data:
            return data[state_variable_name]

    """ misc """

    def get_bot_creation_date(self) -> str:
        pass
    #     datetime_format = "%d.%m.%Y"

    #     # first_user_joined = self._database._database.get_sort_limit(
    #         sort_by=USER_INFO.joined
    #     )
    #     first_user_joined_date = first_user_joined[USER_INFO.joined]

    #     return first_user_joined_date.strftime(datetime_format)
