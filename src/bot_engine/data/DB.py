from dataclasses import dataclass

@dataclass
class DBData:
    stats: str = "stats"
    
    users_count: str = "users_count"
    
    new_users_last_week: str = "new_users_last_week"
    new_users_last_month: str = "new_users_last_month"
    new_users_last_quarter: str = "new_users_last_quarter"

    active_users_last_week: str = "active_users_last_week"
    active_users_last_month: str = "active_users_last_month"
    active_users_last_quarter: str = "active_users_last_quarter"
   
   
DB_DATA = DBData()