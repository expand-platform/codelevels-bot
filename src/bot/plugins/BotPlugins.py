from dataclasses import dataclass

#? bot-engine
from engine.bot.BotConfigs import BotPlugins
from bot.handlers.BotHandlers import BotHandlers
from engine.config.BotConfig import BOT_CONFIG


@dataclass
class MyBotPlugins(BotPlugins):
    def set_handlers(self, handlers: BotHandlers):
        handlers.set_handlers()
        print(f"🟢 Bot handlers set!")
        
        """ bulk updates - data tests """
        # self.db.bulk_update_time(collection="actions")
        
        # self.db.bulk_update(key="test", value=123)
        # self.db.bulk_delete_key(key="test")
        
        # admin_id = int(ADMIN_IDS[0])
        # self.db.bulk_delete(user_id=admin_id, collection="actions")
        




