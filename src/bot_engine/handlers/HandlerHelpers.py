from dataclasses import dataclass
from typing import Any, Optional
from datetime import datetime, timedelta
from random import choices
from string import ascii_lowercase

# ? telebot
from telebot.types import Message

# ? data
from bot_engine.config.BotConfig import BotConfig
from bot_engine.data.Actions import UserAction
from bot_engine.data.DB import DB_DATA
from bot_engine.data.Users import USER_ACTIONS, USER_INFO, AccessLevel
from bots.school_bot.users.types import StudentScheme

# ? components
from bot_engine.bot.Bot import Bot
from bot_engine.database.Database import Database
from bot_engine.plugins.datetime.Scheduler import Scheduler


@dataclass
class HandlerHelpers:
    _bot: Bot
    _database: Database
    bot_config: BotConfig
    scheduler: Scheduler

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
        self._database.save_action(user_action)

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

        self._database.update_user_profile(message)

    def get_data_from_db(
        self, message: Optional[Message], requested_data: str = "stats"
    ) -> dict[str, Any]:
        #! Нужно добавить опции для выбора данных о юзере (мне нужен first_name, к примеру)
        """Gets data from DB using DB_DATA schema"""
        # ? /start user.first_name
        if requested_data == DB_DATA.first_name:
            return {"messages": None, "data": message.from_user.first_name}

        # ? /schedule
        if requested_data == DB_DATA.schedule:
            messages = self.scheduler._helpers.create_schedule_messages()

            return {"messages": messages, "data": None}

        # ? /payment (for studen)
        if requested_data == DB_DATA.payment:
            active_user = self._database.get_active_user(message)
            payment_status_text = "👀 Ты ещё не оплатил(а)"

            if active_user.payment_status:
                payment_status_text = "✅ Ты уже оплатил(а)"

            return {
                "messages": None,
                "data": [
                    active_user.payment_amount,
                    payment_status_text,
                ],
            }

        # ? /version
        if requested_data == DB_DATA.versions:
            active_user = self._database.get_active_user(message)
            messages = self._database.versions_manager.get_latest_versions()

            return {"messages": messages, "data": None}
        
        #? /ps
        if requested_data == DB_DATA.payment_stats:
                users = self._database.get_users()
                paid_amount = unpaid_amount = 0
                
                for user in users:
                    if user.access_level == AccessLevel.USER:
                        if user.payment_status:
                            paid_amount += user.payment_amount
                        else:
                            unpaid_amount += user.payment_amount
                        
                # print("🐍 paid_amount", paid_amount)
                # print("🐍 unpaid_amount", unpaid_amount)
                
                return {"messages": None, "data": [paid_amount, unpaid_amount]} 
        

        #? /usage_stats
        if requested_data == DB_DATA.stats:
            users_count = self._database._database.count(collection_name="users")

            week_ago = datetime.now() - timedelta(days=7)
            month_ago = datetime.now() - timedelta(days=28)
            quarter_ago = datetime.now() - timedelta(days=90)

            # Подсчёт новых пользователей
            new_users_last_week = self._database._database.count(
                collection_name="users",
                count_filter={USER_INFO.joined: {"$gte": week_ago}},
            )
            new_users_last_month = self._database._database.count(
                collection_name="users",
                count_filter={USER_INFO.joined: {"$gte": month_ago}},
            )
            new_users_last_quarter = self._database._database.count(
                collection_name="users",
                count_filter={USER_INFO.joined: {"$gte": quarter_ago}},
            )

            # Подсчёт активных пользователей
            active_users_last_week = self._database._database.count(
                collection_name="users",
                count_filter={
                    "$and": [
                        {USER_INFO.last_seen: {"$gte": week_ago}},
                        {
                            "$expr": {
                                "$ne": [
                                    f"${USER_INFO.last_seen}",
                                    f"${USER_INFO.joined}",
                                ]
                            }
                        },
                    ]
                },
            )
            active_users_last_month = self._database._database.count(
                collection_name="users",
                count_filter={
                    "$and": [
                        {USER_INFO.last_seen: {"$gte": week_ago}},
                        {
                            "$expr": {
                                "$ne": [
                                    f"${USER_INFO.last_seen}",
                                    f"${USER_INFO.joined}",
                                ]
                            }
                        },
                    ]
                },
            )
            active_users_last_quarter = self._database._database.count(
                collection_name="users",
                count_filter={
                    "$and": [
                        {USER_INFO.last_seen: {"$gte": week_ago}},
                        {
                            "$expr": {
                                "$ne": [
                                    f"${USER_INFO.last_seen}",
                                    f"${USER_INFO.joined}",
                                ]
                            }
                        },
                    ]
                },
            )

            """ bot creation date """
            first_user_joined_date = self.get_bot_creation_date()

            return {
                "messages": None,
                "data": [
                    {
                        DB_DATA.users_count: users_count,
                        DB_DATA.new_users_last_week: new_users_last_week,
                        DB_DATA.new_users_last_month: new_users_last_month,
                        DB_DATA.new_users_last_quarter: new_users_last_quarter,
                        DB_DATA.active_users_last_week: active_users_last_week,
                        DB_DATA.active_users_last_month: active_users_last_month,
                        DB_DATA.active_users_last_quarter: active_users_last_quarter,
                        DB_DATA.first_user_joined_date: first_user_joined_date,
                    }
                ],
            }

    def generate_callback_prefix(
        self, handler_type: str = USER_ACTIONS.INLINE_KEYBOARD, prefix_length: int = 4
    ) -> str:
        """create a random string for inline buttons callback prefix like [gwghsg]-*"""
        return "".join(choices(ascii_lowercase, k=prefix_length))

    """ misc """

    def get_bot_creation_date(self) -> str:
        datetime_format = "%d.%m.%Y"

        first_user_joined = self._database._database.find(sort_by=USER_INFO.joined)
        first_user_joined_date = first_user_joined[USER_INFO.joined]

        return first_user_joined_date.strftime(datetime_format)
