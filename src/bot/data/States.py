from telebot.states import State, StatesGroup
from telebot.states.sync.context import StateContext
from dataclasses import dataclass


@dataclass
class BotStates(StatesGroup):
    #? /start (connection token)
    listen_for_token_input: State = State()
    start_token_result: State = State()
    
    # us_save_day_id: State = State()
    # us_schedule_saved: State = State()
    
    # #? /cs
    # cs_save_day_id: State = State()

    # #? /uu
    # uu_select_user: State = State()
    # uu_select_property: State = State()
    # uu_type_new_value: State = State()

    # #? /payment (admin)
    # see_payment_status: State = State() 

BOT_STATES = BotStates()