from dataclasses import dataclass


@dataclass
class DBData:
    """stats"""
    stats: str = "stats"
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


@dataclass
class DBCollections:
    users: str = "users"
    products: str = "products"
    versions: str = "versions"
    actions: str = "actions"
    schedule: str = "schedule"


DB_DATA = DBData()
DB_COLLECTIONS = DBCollections()
