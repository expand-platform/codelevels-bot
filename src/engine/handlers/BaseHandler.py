import re

from dataclasses import dataclass
from typing import Callable, Optional

from telebot.types import Message
from telebot.states import State
from telebot.states.sync.context import StateContext

from engine.bot.Bot import Bot

from engine.data.Actions import USER_ACTIONS
from abc import ABC, abstractmethod

@dataclass
class BaseHandler(ABC):
    bot: Bot

    def register_handler(
        self,
        access_level: list[str],
        callback_method: Callable,
        type: str = USER_ACTIONS.SLASH_COMMAND,
        next_state: Optional[State] = None,
        slash_command: Optional[str] = None,
    ):
        if type == USER_ACTIONS.SLASH_COMMAND:
            self.bot._bot.register_message_handler(
                callback=callback_method,
                commands=[slash_command] if slash_command is not None else [],
                access_level=access_level,
            )

        if type == USER_ACTIONS.INLINE_KEYBOARD:
            self.bot._bot.register_callback_query_handler(
                callback=callback_method,
                func=lambda call: True,
                state=next_state,
                access_level=access_level,
            )

        if type == USER_ACTIONS.TEXT_INPUT:
            self.bot._bot.register_message_handler(
                access_level=access_level,
                callback=callback_method,
                state=next_state,
            )
            
    def sanitize_input(self, user_input: str) -> str:
        """Sanitizes user input to prevent security issues and normalize text input."""
        # Remove leading/trailing whitespace
        sanitized = user_input.strip()
        # Replace multiple spaces/tabs/newlines with a single space
        sanitized = re.sub(r"\s+", " ", sanitized)
        # Remove potentially dangerous/special characters except basic punctuation
        sanitized = re.sub(r"[^\w\s.,!?@#\-]", "", sanitized)
        # Optionally, limit length (e.g., 512 chars)
        sanitized = sanitized[:512]
        return sanitized
    
    
    def get_format_data(self, requested_variable, data: dict):
        return data.get(requested_variable, "")

    # def finish_sequence(self, state: StateContext):
    #     state.delete()
