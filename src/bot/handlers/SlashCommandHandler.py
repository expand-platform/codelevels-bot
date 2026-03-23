from typing import Optional

from websockets import State

from bot.api.DjangoAPI import DjangoAPI, django_api
from bot.config.BotCommands import BOT_COMMANDS
from engine.handlers.SlashCommands import BaseSlashCommandHanlder

from dataclasses import dataclass, field
from telebot.types import Message
from engine.users.Users import ACCESS_LEVEL, AccessLevel

from dataclasses import dataclass


@dataclass
class SlashCommandHandler(BaseSlashCommandHanlder):
    api_client: DjangoAPI

    def set_authenticated_start(
        self,
        slash_command_name: str,
        message: Message,
        error_messages: str,
        link_preview_disabled: bool,
    ):
        access_level = self.api_client.get_access_level(message.from_user.id)
        print("🐍 Filters.py user_access_level: ", access_level)

        if access_level is not ACCESS_LEVEL.VISITOR:
            self.bot._send_messages(
                chat_id=message.chat.id,
                messages=error_messages,
                link_preview_disabled=link_preview_disabled,
            )

    """ overriden send_messages to handle authenticated commands separately"""

    #! Сделать if_authenticated_command декоратором и юзать его в нужных местах, а не плодить методы для каждой команды

    def send_messages(
        self,
        slash_command_name: str,
        access_level: list[AccessLevel],
        messages: str | list[str],
        next_state: Optional[State] = None,
        error_messages: Optional[str | list[str]] = None,
        link_preview_disabled: bool = True,
    ):
        """simple slash command with text"""
        print("send_message() from SlashCommandHandlers")

        @self._bot.message_handler(
            commands=[slash_command_name],
            access_level=access_level,
        )
        def handle_slash_command(message: Message):
            if slash_command_name == BOT_COMMANDS.start:
                self.set_authenticated_start(
                    slash_command_name=slash_command_name,
                    message=message,
                    error_messages=error_messages,
                    link_preview_disabled=link_preview_disabled,
                )
                return

            self.bot._send_messages(
                chat_id=message.chat.id,
                messages=messages,
                link_preview_disabled=link_preview_disabled,
            )
            if next_state:
                self.bot._bot.set_state(
                    user_id=message.from_user.id,
                    chat_id=message.chat.id,
                    state=next_state,
                )
