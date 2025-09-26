from dataclasses import dataclass, field
from typing import Optional

#? telebot
from telebot import TeleBot
from telebot.types import Message

#? config
from bot_engine.config.BotConfig import BotConfig

#? data
from bot_engine.data.Users import ACCESS_LEVEL
from bot_engine.data.Database import DATABASE_ACTIONS, MessagePosition
from bot_engine.data.Generator import *

#? engine
from bot_engine.bot.Bot import Bot
from bot_engine.database.Database import Database
from bot_engine.languages.Languages import Languages
from bot_engine.handlers.InlineKeyboard import InlineKeyboardHandlers

#? plugins
from bot_engine.handlers.HandlerHelpers import HandlerHelpers
from bot_engine.plugins.datetime.Scheduler import Scheduler


@dataclass
class SlashCommandHanlders:
    """ slash command handlers """
    database: Database
    languages: Languages
    bot: Bot
    bot_config: BotConfig
    scheduler: Scheduler
    
    #? private variables
    _bot: TeleBot = field(init=False)
    _messages: dict = field(init=False)
    _buttons: dict = field(init=False)
    _InlineKeyboard: InlineKeyboardHandlers = field(init=False)
    _Helpers: HandlerHelpers = field(init=False)
    


    def __post_init__(self):
        self._bot = self.bot._bot
        self._messages = self.languages.get_messages()
        self._buttons = self.languages.get_button_texts()
 
        self._Helpers = HandlerHelpers(_bot=self.bot, _database=self.database, bot_config=self.bot_config, scheduler=self.scheduler)

    
    def send_messages(
        self,
        messages: str | list[str],
        slash_command_name: str,
        access_level: list[str] = [
            ACCESS_LEVEL.USER,
            ACCESS_LEVEL.ADMIN,
            ACCESS_LEVEL.SUPER_ADMIN,
        ],
        link_preview_disabled: bool = False, 
    ):
        """ simple slash command with text """
        @self._bot.message_handler(commands=[slash_command_name], access_level=access_level)
        def handle_slash_command(message: Message):
            self.bot._send_message(chat_id=message.chat.id, messages=messages, link_preview_disabled=link_preview_disabled)
            self._Helpers.record_action(message, slash_command_name)
    
    
    def send_messages_with_db_data(self,
        command_name: str,
        messages: str | list[str],
        db_data: str,

        #? optional        
        access_level: list[str] = [
            ACCESS_LEVEL.USER,
            ACCESS_LEVEL.ADMIN,
            ACCESS_LEVEL.SUPER_ADMIN,
        ],
        link_preview_disabled: bool = False,   
        
        database_message_position: str = MessagePosition.before
    ):
        """ simple slash command with text """
        #! Скорее всего, придётся допиливать ещё и контроль position
        @self._bot.message_handler(commands=[command_name], access_level=access_level)
        def handle_start(message: Message):
            collected_messages, collected_data = self._Helpers.get_data_from_db(requested_data=db_data, message=message).values()
            
            # print("🐍 collected_data",collected_data)
            # print("🐍 collected_messages",collected_messages)
            
            if collected_data and not collected_messages:
                # print("if collected_data and not collected_messages")
                self.bot._send_message(chat_id=message.chat.id, messages=messages, format_variables=collected_data, link_preview_disabled=link_preview_disabled)
                return
                
            #? when db also needs to send messages...
            if database_message_position == MessagePosition.before:
                # print("if MessagePosition.before")
                self.bot._send_message(chat_id=message.chat.id, messages=messages, link_preview_disabled=link_preview_disabled)
                self.bot._send_message(chat_id=message.chat.id, messages=collected_messages)
                
            elif database_message_position == MessagePosition.after:
                # print("if MessagePosition.after")
                self.bot._send_message(chat_id=message.chat.id, messages=collected_messages)
                self.bot._send_message(chat_id=message.chat.id, messages=messages, link_preview_disabled=link_preview_disabled)
                
                
                 
                
            # else:
            #     self.bot._send_message(chat_id=message.chat.id, messages=collected_messages, format_variables=collected_data, link_preview_disabled=link_preview_disabled)
            
            # elif database_message_position == MessagePosition.after:
            #     if collected_messages:
            #         self.bot._send_message(chat_id=message.chat.id, messages=messages, link_preview_disabled=link_preview_disabled)
            #         self.bot._send_message(chat_id=message.chat.id, messages=collected_messages)
                
            #     else:
            #         collected_db_data = self._Helpers.get_data_from_db(requested_data=db_data, message=message)
            #         self.bot._send_message(chat_id=message.chat.id, messages=collected_messages, format_variables=collected_data, link_preview_disabled=link_preview_disabled)
                
                
            self._Helpers.record_action(message, command_name)


    def send_messages_with_keyboard(self, 
        slash_command_name: str,
        messages: str | list[str],
        button_texts: list[str],
        
        #? keyboard-specific 
        reply_messages: list[str],
        database_action: str,
        
        #? optional
        access_level: list[str] = [
            ACCESS_LEVEL.USER,
            ACCESS_LEVEL.ADMIN,
            ACCESS_LEVEL.SUPER_ADMIN,
        ],
        link_preview_disabled: bool = False,
    ):
        """ send messages with attached keyboard to the last message """
        #? достаём префикс из keyboard + вешаем его сюда
        callback_prefix = self._Helpers.generate_callback_prefix()
        print("🐍 callback_prefix for buttons: ",callback_prefix)
        
        user_id = 123

        #? create keyboard
        #? send keyboard with last message 
        @self._bot.message_handler(commands=[slash_command_name], access_level=access_level)
        def handle_slash_command_with_keyboard(message: Message):
            keyboard = self._InlineKeyboard.create_keyboard_from_text(button_texts, callback_prefix)
            self.bot._send_message(chat_id=message.chat.id, messages=messages, link_preview_disabled=link_preview_disabled, reply_markup=keyboard)
            self._Helpers.record_action(message, slash_command_name)
            
            global user_id
            user_id = message.chat.id
            
        print("🐍 recepient", user_id)
        
        #! Либо же вообще слушатель кнопок вынести в отдельную функцию, чтобы меньше параметров
        #! (button_texts, callback_prefix, db_action, )
    
        #? listen for button presses
        #? логика для каждой кнопки, например - для выбора языка + сохранение в БД
        @self._bot.callback_query_handler(func=lambda call: call.data.startswith(callback_prefix))
        def handle_button_callbacks(call):
            print("🐍 call: ",call)
            self._bot.answer_callback_query(call.id, "")
            print("🐍 data from button: ",call.data)

            global user_id
            print("🐍 user_id (2): ",user_id)
            
            #? логика базы данных
            #? Например, сохраняем 
            if database_action == DATABASE_ACTIONS.save_language:
                self.database.update_user(user_id, key="language", value=call.data)
            
            #? отправка сообщения в ответ на действие пользователя
            self.bot._send_message(chat_id=user_id, messages=reply_messages, link_preview_disabled=link_preview_disabled)



        

