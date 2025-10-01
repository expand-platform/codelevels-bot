from dataclasses import dataclass, field
from typing import Any, Optional

from bot_engine.data.Database import DB_ACTIONS
from bot_engine.data.Users import USER_ACTIONS


@dataclass
class TempStorageVariables:
    day_id: str = "day_id"
    new_schedule_text: str = "new_schedule_text"


STORAGE_VARIABLES = TempStorageVariables()


@dataclass
class TempStorage:
    _dict: dict = field(init=False)
    
    def __post_init__(self):
        self._dict = {}

    def show_storage(self) -> None:
        print(self._dict)

    def save_to_dict(self, user_id: int, key: str, value: Any) -> None:
        if user_id not in self._dict: 
            self._dict[user_id] = {}
        self._dict[user_id][key] = value

    def save(
        self,
        user_id: int,
        db_action: str,
        button_id: Optional[int] = None,
        text: Optional[str] = None,
        handler_type: str = USER_ACTIONS.INLINE_KEYBOARD,
    ) -> None:
        
        print("🐍 text",text)
        print("🐍 button_id",button_id)
        print("🐍 self._dict before save",self._dict)
        
        """advanced saving based on db_action and handler type"""
        if handler_type == USER_ACTIONS.INLINE_KEYBOARD:
            if db_action == DB_ACTIONS.update_schedule:
                self.save_to_dict(
                    user_id=user_id, key=STORAGE_VARIABLES.day_id, value=button_id
                )
            if db_action == DB_ACTIONS.clean_schedule:
                self.save_to_dict(
                    user_id=user_id, key=STORAGE_VARIABLES.day_id, value=button_id
                )

        if handler_type == USER_ACTIONS.TEXT_INPUT:
            if db_action == DB_ACTIONS.update_schedule:
                self.save_to_dict(
                    user_id=user_id, key=STORAGE_VARIABLES.new_schedule_text, value=text
                )
        self.show_storage()

    def get_user_data(self, user_id: int) -> dict[str, Any]:
        """return stored data for a given user"""
        self.show_storage()
        return self._dict.get(user_id, {})

    def get_value(self, user_id: int, key: Any) -> Any:
        self.show_storage()
        return self._dict.get(user_id, {}).get(key)

    def clean_storage(self) -> None:
        self._dict.clear()
        print("♻ storage cleaned")
        self.show_storage()

TEMP_STORAGE = TempStorage()