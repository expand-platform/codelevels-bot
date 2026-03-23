from dataclasses import dataclass, asdict
from typing import Optional
from engine.users.Users import USER_ACTIONS
from datetime import datetime

@dataclass
class UserAction:
    SLASH_COMMAND = "slash_command"
    STATE = "state"
    INLINE_KEYBOARD = "inline_keyboard"
    REPLY_KEYBOARD = "reply_keyboard"


@dataclass
class Activation:
    BEFORE_MESSAGE = "before_message"
    AFTER_MESSAGE = "after_message"


@dataclass
class SendWithMessage:
    FIRST = "first_message"
    LAST = "last_message"


# @dataclass
# class UserAction:
#     user_id: int = 0
#     chat_id: int = 0
#     first_name: str = ""
#     username: str = ""
    
#     interaction_type: str = USER_ACTIONS.SLASH_COMMAND
#     value: Optional[str] = ""
    
#     time: datetime = datetime.now()
    
#     def to_dict(self):
#         dict = asdict(self)
#         return dict
    