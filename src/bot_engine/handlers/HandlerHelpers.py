from dataclasses import dataclass, field
from typing import Optional

from telebot import TeleBot
from telebot.types import Message

from bot_engine.bot.Bot import Bot
from bot_engine.data.Actions import UserAction
from bot_engine.data.Users import USER_ACTIONS
from bot_engine.database.Database import Database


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
        