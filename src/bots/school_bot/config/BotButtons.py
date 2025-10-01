from dataclasses import dataclass

@dataclass
class BotButtons:
    languages: str = "languages"
    days_of_the_week: str = "days_of_the_week"
    
    

@dataclass
class CallbackProperties:
    language: str = "language"

BOT_BUTTONS = BotButtons()