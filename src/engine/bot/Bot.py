from typing import Optional, Union
from dataclasses import dataclass, field

from telebot import TeleBot
from telebot.types import InlineKeyboardMarkup
from telebot.states.sync.middleware import StateMiddleware
from telebot.custom_filters import StateFilter, IsDigitFilter, TextMatchFilter

#? bot engine
from engine.api.API import AbstractAPI
from engine.bot.Filters import BaseAccessLevelFilter
from engine.config.BotConfig import BaseAppConfig

#? data
from engine.data.Bot import * 


@dataclass
class Bot:
    app_config: BaseAppConfig 
    api_client: AbstractAPI
    
    _bot: TeleBot = field(init=False)


    def __post_init__(self):
        self._bot = TeleBot(token=self.app_config.bot_token, use_class_middlewares=True)

    def get_user_first_name(self, user_id: int) -> str:
        user = self._bot.get_chat(user_id)
        return user.first_name if user else ""
    
    def get_user_username(self, user_id: int) -> str:
        user = self._bot.get_chat(user_id)
        return user.username if user else ""

    def start(self) -> TeleBot:
        if self._bot:
            self.set_middleware()
            self.tell_super_admin(["Начинаю работу...", "/start"])

        bot_username = self.get_bot_data("username")
        print(f"🟢 Бот @{bot_username} подключён! Нажми /start для начала")

        self._bot.infinity_polling(
            timeout=5,
            skip_pending=True,
            long_polling_timeout=20,
            restart_on_change=(self.app_config.environment in ["testing", "development"]),
        )

        return self._bot


    def disconnect(self) -> None:
        self._bot.stop_bot()
        print("бот выключен ❌")


    def get_bot_data(self, requested_data: str) -> str:
        all_bot_info = self._bot.get_me()
        return getattr(all_bot_info, requested_data)


    def set_middleware(self) -> None:
        self._bot.add_custom_filter(StateFilter(self._bot))
        self._bot.add_custom_filter(IsDigitFilter())
        self._bot.add_custom_filter(TextMatchFilter())
        self._bot.add_custom_filter(BaseAccessLevelFilter(self.api_client))

        self._bot.setup_middleware(StateMiddleware(self._bot))


    def tell_admins(self, messages: Union[str, list[str]]):
        for admin_id in self.app_config.admin_ids:
            self._send_messages(chat_id=admin_id, messages=messages)


    def tell_super_admin(self, messages: str | list[str]):
        self._send_messages(chat_id=self.app_config.super_admin_id, messages=messages)


    def _send_messages(
        self,
        chat_id: int,
        messages: list[str],
        parse_mode=ParseMode.MARKDOWN,
        reply_markup: Optional[InlineKeyboardMarkup] = None,
        link_preview_disabled: Optional[bool] = False,
    ):
        """Sends multiple messages """
        
        if isinstance(messages, str):
            messages = [messages]

        for i, message in enumerate(messages):
            if "{first_name}" in message:
                first_name = self.get_user_first_name(chat_id)
                message = message.format(first_name=first_name)
            
            if "{username}" in message:
                username = self.get_user_username(chat_id)
                message = message.format(username=username)

            self._bot.send_message(
                chat_id=chat_id,
                text=message,
                parse_mode=parse_mode,
                reply_markup=reply_markup,
                disable_web_page_preview=link_preview_disabled,
            )
        