from dataclasses import dataclass
from typing import Optional, List

#? bot engine
from bot_engine.utils.Dotenv import Dotenv

dotenv = Dotenv()

@dataclass
class BotConfig:
    """ sets bot-level config (local level) """
    #? bots
    active_bot: str
    bot_token: str

    #? configs
    environment: str
    port: int
    default_language: str

    #? DB
    database_name: str
    database_token: str
    super_admin_id: int
    admin_ids: List[int]

    #? APIs
    binance_token: str
    binance_secret: str
    binance_testnet_token: str
    binance_testnet_secret: str

    #? database (legacy fields)
    database_connections_limit: Optional[int] = 1
    replica_name: Optional[str] = ""
    users_collection: Optional[str] = "users"
    products_collection: Optional[str] = "products"
    versions_collection: Optional[str] = "versions"

    #? bot settings
    user_id_key: Optional[str] = "user_id"
    chat_id_key: Optional[str] = "chat_id"


BOT_CONFIG = BotConfig(
    active_bot=dotenv.get("ACTIVE_BOT") or "",
    bot_token=dotenv.get("BOT_TOKEN") or "",
    environment=dotenv.get("ENVIRONMENT") or "DEVELOPMENT",
    port=dotenv.get_int("PORT") or 8000,
    default_language=dotenv.get("DEFAULT_LANGUAGE") or "ru",
    database_name=dotenv.get("DATABASE_NAME") or "",
    database_token=dotenv.get("DATABASE_TOKEN") or "",
    super_admin_id=dotenv.get_int("SUPER_ADMIN_ID"),
    admin_ids=dotenv.get_list_of_ints("ADMIN_IDS"),
    binance_token=dotenv.get("BINANCE_API_KEY") or "",
    binance_secret=dotenv.get("BINANCE_SECRET_KEY") or "",
    binance_testnet_token=dotenv.get("BINANCE_TESTNET_API_KEY") or "",
    binance_testnet_secret=dotenv.get("BINANCE_TESTNET_SECRET_KEY") or ""
)
