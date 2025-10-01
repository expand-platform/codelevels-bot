from telebot.handler_backends import State, StatesGroup
from dataclasses import dataclass


class BotStates(StatesGroup):
    #? /us
    us_save_day_id = State()
    us_schedule_saved = State()
    
    #? /cs
    cs_save_day_id = State()
    # cs_2_schedule_cleaned = State()

