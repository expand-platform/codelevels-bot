from datetime import datetime
from dataclasses import dataclass, field

#? schedule
from apscheduler.schedulers.background import BackgroundScheduler
from apscheduler.triggers.cron import CronTrigger

#? core
from engine.config.BotConfig import BaseAppConfig
# # from engine.old.DatabaseMongo import DatabaseMongo
# from engine.old.MongoDB import MongoDB
from engine.languages.Languages import Languages
from engine.bot.Bot import Bot

#? plugins
# from engine.plugins.datetime.SchedulerHelpers import SchedulerHelpers

@dataclass
class Scheduler:
    bot: Bot 
    # database: DatabaseMongo
    config: BaseAppConfig
    languages: Languages
    
    _scheduler: BackgroundScheduler = field(init=False)
    # _helpers: SchedulerHelpers = field(init=False)
    
    
    def __post_init__(self):
        self._scheduler = BackgroundScheduler()
        # self._helpers = SchedulerHelpers(self.bot, self.database, self.config, self.languages)
        self._messages = self.languages._messages
        
        
    def set_scheduled_tasks(self):
        self.set_weekly_tasks()
        self.set_monthly_tasks()
        
        self._scheduler.start()
        
        
    def set_weekly_tasks(self):
        self._scheduler.add_job(self.make_weekly_backup, CronTrigger(day_of_week='mon', hour=10, minute=0))
        print(f"Weekly tasks set! 🆗")
        

    def set_monthly_tasks(self):
        self._scheduler.add_job(self.make_monthly_data_refresh, 'cron', day='last', hour=10, minute=0)
        print(f"Monthly tasks set! 🆗")

    
    def get_current_time(self) -> str:
        current_datetime = datetime.now()
        formatted_datetime = current_datetime.strftime("%Y-%m-%d %H:%M:%S")
        print("Formatted date and time:", formatted_datetime)
        
        return formatted_datetime
        
        
    def make_monthly_data_refresh(self):
        self.bot.tell_admins(messages=self.messages["monthly_data_refresh"]["intro"])
        
        # updates user under the hood
        # ? no need to do "sync-cache-remote"
        self.database.make_monthly_reset()
            
        print(f"Monthly reset completed 🤙")
        self.bot.tell_admins(messages=self.messages["monthly_data_refresh"]["success"])
            
        
    def make_weekly_backup(self):
        self.bot.tell_admins(messages=self.messages["weekly_replica"]["intro"])
        
        # replicate all collections
        MongoDB().replicate_collection(collection_name="users")
        MongoDB().replicate_collection(collection_name="versions")
        
        self.bot.tell_admins(messages=self.messages["weekly_replica"]["success"])
        
    
    def week_of_month(self, dt):
        first_day = dt.replace(day=1)
        date_of_month = dt.day
        adjusted_dom = date_of_month + first_day.weekday()  # Weekday ranges from 0 (Monday) to 6 (Sunday)
        return (adjusted_dom - 1) // 7 + 1
    

    def make_monthly_reset(self):
        users = self.get_users()
        
        for user in users:
            #? reset lessons
            if user["access_level"] == "student":
                self.update_user(user=user, key="done_lessons", new_value=0)
                self.update_user(user=user, key="lessons_left", new_value=user["max_lessons"])
                self.update_user(user=user, key="payment_status", new_value=False)
            
        print(f"Monthly reset completed 🤙")



