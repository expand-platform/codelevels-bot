from dataclasses import dataclass

@dataclass
class DatabaseAdapters:
    MONGODB = "mongoDB"
    SQLITE = "SQLite"
    
DATABASE_ADAPTERS = DatabaseAdapters()