#? bot engine
from bot_engine.capsules.Bots import Bots

#? config
from bot_engine.config.BotConfig import BOT_CONFIG

bots = Bots(active_bot=BOT_CONFIG.active_bot)
bots.select_bot()

