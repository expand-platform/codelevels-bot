from dataclasses import dataclass


@dataclass
class BotCommands:
    start: str = "start"
    conditions: str = "conditions"
    levels: str = "levels"
    facts: str = "facts"
    strategy: str = "strategy"
    info: str = "info"
    # education: str = "education"
    # payment: str = "payment"
    # prices: str = "prices"

    
BOT_COMMANDS = BotCommands()
