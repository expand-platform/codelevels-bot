from dataclasses import dataclass

@dataclass
class GuestCommands:
    start: str = "start_guests"

@dataclass
class UserCommands:
    start: str = "start"
    schedule: str = "schedule"
    homework: str = "homework"
    payment: str = "payment"
    card: str = "card"
    version: str = "version"

@dataclass

class AdminCommands:
    ps: str = "ps" # payment_stats
    us: str = "us" # update schedule
    cs: str = "cs" # clean schedule
    
    # db_clear: str = "db_clear"
    # db_fill: str = "db_fill"
    # monthly_reset: str = "monthly_reset"

    # schedule_edit: str = "schedule_edit"
    # schedule_clear: str = "schedule_clear"
    # payment_edit: str = "payment_edit"

    # version: str = "version"
    # version_add: str = "version_add"
    # version_clear: str = "version_clear"

    # income: str = "income"

    # Новые атрибуты для сообщений с префиксами
    # monthly_data_refresh: str = "monthly_data_refresh"
    # weekly_replica: str = "weekly_replica"
    # replica: str = "replica"
    # bulk_editor: str = "bulk_editor"
    # remove_user: str = "remove_user"
    # payment_admin: str = "payment_admin"
    # schedule_admin: str = "schedule_admin"
    # update_user: str = "update_user"
    # see_user: str = "see_user"
    


GUEST_COMMANDS = GuestCommands()
USER_COMMANDS = UserCommands()
ADMIN_COMMANDS = AdminCommands()
