from dataclasses import dataclass
from typing import Optional


@dataclass
class DBAdapters:
    MONGODB = "mongoDB"
    SQLITE = "SQLite"


@dataclass
class MessagePosition:
    before: str = "before"
    after: str = "after"


@dataclass
class ReturnDBFormatScheme:
    message: str = "message"
    data: str = "data"

@dataclass
class ReturnDBFormat:
    messages: Optional[str | list[str]] = None
    data: Optional[list] | Optional[str]  = None


@dataclass
class DBData:
    """stats"""
    users_stats: str = "users_stats"
    payment_stats: str = "payment_stats"

    users_count: str = "users_count"

    new_users_last_week: str = "new_users_last_week"
    new_users_last_month: str = "new_users_last_month"
    new_users_last_quarter: str = "new_users_last_quarter"

    active_users_last_week: str = "active_users_last_week"
    active_users_last_month: str = "active_users_last_month"
    active_users_last_quarter: str = "active_users_last_quarter"

    """ version """
    versions: str = "version"

    """ user data """
    first_user_joined_date: str = "first_user_joined_date"
    first_name: str = "first_name"
    schedule: str = "schedule"
    payment: str = "payment"
    
    """ lists """
    user_list: str = "user_list"
    user_payment_status: str = "user_payment_status"
    user_properties: str = "user_properties"


#! Тут можно брать ключи из USER_COMMANDS or ADMIN_COMMANDS
@dataclass
class DBActions:
    save_language: str = "save_language"
    update_schedule: str = "update_schedule"  # ? /us
    clean_schedule: str = "clean_schedule"  # ? /cs
    update_user: str = "update_user"  # ? /uu
    update_payment_status: str = "update_payment_status"  # ? /payment (admin)
    


@dataclass
class DBCollections:
    users: str = "users"
    products: str = "products"
    versions: str = "versions"
    actions: str = "actions"
    schedule: str = "schedule"


@dataclass
class ScheduleScheme:
    id: str = "id"
    name: str = "name"
    lessons: str = "lessons"


DB_DATA = DBData()
DB_COLLECTIONS = DBCollections()
DB_ACTIONS = DBActions()
DB_ADAPTERS = DBAdapters()
DB_RESULT = ReturnDBFormatScheme()
