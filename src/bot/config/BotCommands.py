from dataclasses import dataclass


@dataclass
class BotCommands:
    start: str = "start"
    # conditions: str = "conditions"
    # levels: str = "levels"
    # facts: str = "facts"
    # strategy: str = "strategy"
    # info: str = "info"
    # faq: str = "faq"
    
    # #? admin
    # stats: str = "stats"

@dataclass
class BotMessages:
    start_token: str = "start"
    start_token_success: str = "start_token_success"
    start_token_error: str = "start_token_error"
    start_already_authenticated: str = "start_already_authenticated"

    
BOT_COMMANDS = BotCommands()
BOT_MESSAGES = BotMessages()