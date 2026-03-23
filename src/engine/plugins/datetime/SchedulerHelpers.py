from datetime import datetime
from dataclasses import dataclass, field

from pymongo.collection import Collection

# ? core
from engine.config.BotConfig import BaseAppConfig
from engine.data.Database import DB_COLLECTIONS
# # from engine.old.DatabaseMongo import DatabaseMongo
# from engine.old.MongoDB import MongoDB
from engine.languages.Languages import Languages
from engine.bot.Bot import Bot


SCHEDULE_DAYS = [
    {"id": 0, "name": "Понедельник", "lessons": ""},
    {"id": 1, "name": "Вторник", "lessons": ""},
    {"id": 2, "name": "Среда", "lessons": ""},
    {"id": 3, "name": "Четверг", "lessons": ""},
    {"id": 4, "name": "Пятница", "lessons": ""},
    {"id": 5, "name": "Суббота", "lessons": ""},
    {"id": 6, "name": "Воскресенье", "lessons": ""},
]


@dataclass
class SchedulerHelpers:
    bot: Bot
    # database: DatabaseMongo
    config: BaseAppConfig
    languages: Languages

    def __post_init__(self):
        # self.schedule_collection = schedule_collection
        # self.days = list(schedule_collection.find({}))
        pass

    def get_days(self):
        return list(self.database.get_all(DB_COLLECTIONS.schedule))

    # ? get scheduled lessons from a specific day
    def get_schedule(self, day_id: int) -> str:
        day = self.schedule_collection.find_one(filter={"id": day_id})
        print("🐍 day info (mongo): ", day)
        return day["lessons"]

    def check_days_integrity(self):
        if len(self.days) < 7:
            print("Не все дни в порядке...")
            self.create_days()
        else:
            print("Все 7 дней расписания на месте!")

    #! depends on SCHEDULE_DAYS
    def create_days(self):
        for day in SCHEDULE_DAYS:
            self.schedule_collection.insert_one(day)
            print(f"day {day} created in schedule!")

    #! depends on SCHEDULE_DAYS
    def change_day_schedule(self, day_id: int, new_schedule: str):
        self.schedule_collection.update_one(
            filter={"id": day_id}, update={"$set": {"lessons": new_schedule}}
        )
        print(f"Schedule for { SCHEDULE_DAYS[day_id]["name"]} successfully changed! ")

    def create_schedule_messages(self):
        days = self.get_days()
        messages = []

        for day in days:
            if day["lessons"] != "":
                messages.append(day["lessons"])

            print("🐍 messages: ", messages)

        return messages

    def clear_schedule(self):
        self.schedule_collection.update_many({}, {"$set": {"lessons": ""}})
        print("Schedule cleared!")
