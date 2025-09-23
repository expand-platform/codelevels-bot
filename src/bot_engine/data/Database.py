from dataclasses import dataclass


@dataclass
class DatabaseAdapters:
    MONGODB = "mongoDB"
    SQLITE = "SQLite"


@dataclass
class MessagePosition:
    before: str = "before"
    after: str = "after"


@dataclass
class DatabaseActions:
    save_language = "save_language"


DATABASE_ADAPTERS = DatabaseAdapters()
DATABASE_ACTIONS = DatabaseActions()
