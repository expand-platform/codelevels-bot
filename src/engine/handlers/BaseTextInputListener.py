from dataclasses import dataclass
from os import error
from typing import Callable, Optional

from telebot.types import Message
from telebot.states import State
from telebot.states.sync.context import StateContext

from engine.api.API import AbstractAPI
from engine.bot.Bot import Bot

from engine.data.APIUserData import UserInputPOSTRequestData
from engine.data.Actions import USER_ACTIONS
from engine.handlers.BaseHandler import BaseHandler
from engine.users.Users import AccessLevel




@dataclass
class BaseTextInputListener(BaseHandler):
    bot: Bot
    api_client: AbstractAPI

    def set_input_listener(
        self,
        access_level: list[str],
        current_state: State,
        next_state: Optional[State] = None,
        next_step_message: Optional[str] = None,
        api_method: Optional[str] = None,
        api_endpoint_url: Optional[str] = None,
        success_messages: Optional[str | list[str]] = None,
        error_messages: Optional[str | list[str]] = None,
    ):
        def handle_text_input(message: Message, state: StateContext):
            """handles next state & next message"""
            user_input = message.text if message.text else ""
            sanitized_input = self.sanitize_input(user_input=user_input)

            response_data = None

            if api_method:
                data=UserInputPOSTRequestData(
                    user_input=sanitized_input,
                    telegram_user_id=message.from_user.id,
                    telegram_first_name=message.from_user.first_name,
                )
                
                api_function = self.api_client.select_method(api_method)

                response_data = api_function(
                    endpoint_url=api_endpoint_url,
                    data=data.__dict__,
                )

                self.reply_to_response(
                    response=response_data,
                    chat_id=message.chat.id,
                    success_messages=success_messages,
                    error_messages=error_messages,
                )

            if next_state:
                self.bot._bot.set_state(
                    user_id=message.from_user.id,
                    chat_id=message.chat.id,
                    state=next_state,
                )
            else:
                self.bot._bot.delete_state(
                    user_id=message.from_user.id,
                    chat_id=message.chat.id,
                )
                state.delete()

            if next_step_message:
                self.bot._send_messages(
                    chat_id=message.chat.id,
                    messages=next_step_message,
                )

        self.register_handler(
            access_level=access_level,
            type=USER_ACTIONS.TEXT_INPUT,
            next_state=current_state,
            callback_method=handle_text_input,
        )

    def reply_to_response(
        self,
        response,
        chat_id: int,
        success_messages: Optional[str | list[str]] = None,
        error_messages: Optional[str | list[str]] = None,
    ):
        if "error" in response:
            error_msg = response.get("error", error_messages)
            
            self.bot._send_messages(
                chat_id=chat_id,
                messages=error_msg,
            )
            return
        else:
            if success_messages:
                self.bot._send_messages(
                    chat_id=chat_id,
                    messages=success_messages,
                )
            return response
