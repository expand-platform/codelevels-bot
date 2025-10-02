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
    uu: str = "uu" # update user
    payment: str = "payment" 


GUEST_COMMANDS = GuestCommands()
USER_COMMANDS = UserCommands()
ADMIN_COMMANDS = AdminCommands()
