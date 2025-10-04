from time import sleep
from typing import Optional
from apscheduler.schedulers.background import BackgroundScheduler

from telebot import TeleBot
from telebot.types import Message
from telebot.apihelper import ApiException

#? data
from bot_engine.config.BotConfig import BotConfig, Environment
from bots.sport_home_bot.data.Bot import ParseMode
from bots.sport_home_bot.data.CSVSchemes import CSVProduct, ChangedCSVProduct
from bots.sport_home_bot.data.messages import messages
from bots.sport_home_bot.data.dataclass import FIELDS
from bots.sport_home_bot.data.BotConfig import FALLBACK_CHAT_ID

from bots.sport_home_bot.database.mongodb import Database, DB_COLLECTIONS, STATS_DOCUMENT
from bots.sport_home_bot.parser.CSVParser import CSVParser
from bots.sport_home_bot.parser.zelart_parser import PrestaShopScraper



class HandlerHelpers:
    def __init__(self, bot: TeleBot, database: Database, bot_config: BotConfig, scheduler: BackgroundScheduler, parser: PrestaShopScraper, csv_parser: CSVParser):
        self.SLEEP_TIME = 1.2  
        
        self.bot_config = bot_config
        
        self.db = database
        self.bot = bot
        self.scheduler = scheduler
        
        self.zelart_parser = parser
        self.csv_parser = csv_parser
        
        self._messages = messages
        
    def schedule_parse_time(self, hour: int = 19, minute: int = 0) -> None:
        self.scheduler.remove_all_jobs()

        if self.bot_config.environment == Environment.production:
            if hour >= 3:
                hour -= 3
            else:
                hour = 24 + (hour - 3)
            
            self.scheduler.add_job(
                func=self.parse_csv,
                trigger='cron',
                args=[FALLBACK_CHAT_ID],
                hour=hour,
                minute=minute
            )
            self.scheduler.add_job(
                func=self.parse_products,
                trigger='cron',
                args=[FALLBACK_CHAT_ID],
                hour=hour,
                minute=minute+1
            )
            

        else:
            self.scheduler.add_job(
                func=self.parse_csv,
                trigger='cron',
                args=[FALLBACK_CHAT_ID],
                hour=hour,
                minute=minute
            )
            self.scheduler.add_job(
                func=self.parse_products,
                trigger='cron',
                args=[FALLBACK_CHAT_ID],
                hour=hour,
                minute=minute+1
            )
        
        #? print(scheduler.get_jobs())
        print(f"🟢 Products check will start at {hour}:{minute}")


    def parse_products(self, chat_id: int = FALLBACK_CHAT_ID):
        """ check all products in DB and updates them  """
        all_products_change_status = False
        self.zelart_parser.login()
        
        products = self.db.get_products()
        count = len(products)
        counter = 0
        
        self.bot.send_message(chat_id=chat_id, text=messages.parse_start_parsing)
        sent_message = self.bot.send_message(chat_id=chat_id, text=messages.parse_progress_bar.format(counter, count))
        
        for product_from_database in products:
            counter += 1
            url = product_from_database["url"]
            product = self.zelart_parser.scrape_product_info(url)
            
            try:
                self.bot.edit_message_text(
                    chat_id=chat_id,
                    message_id=sent_message.id,
                    text=messages.parse_progress_bar.format(counter, count)
                )
            except ApiException as e:
                if e.result.status_code == 429:
                    retry_after = int(e.result.json()['parameters']['retry_after'])
                    print(f"🐍 retry_after {retry_after} seconds...")
                    sleep(retry_after)
                    
                    self.bot.edit_message_text(
                        chat_id=chat_id,
                        message_id=sent_message.id,
                        text=messages.parse_progress_bar.format(counter, count)
                    )

            #? Remove product if not exists
            if isinstance(product, str) or product is None:
                self._handle_removed_product(chat_id, url)
                all_products_change_status = True
                continue

            product_change_status = self._handle_product_change(chat_id, product_from_database, product, url)
            if product_change_status:
                all_products_change_status = True

        self._notify_final_status(chat_id, all_products_change_status)


    def _handle_removed_product(self, chat_id: int, url: str) -> None:
        delete_result = self.db.remove_product_by_url(url)
        
        if delete_result:
            self.bot.send_message(chat_id, messages.parse_product_was_removed.format(url))
            sleep(self.SLEEP_TIME)


    def _handle_product_change(self, chat_id: int, product_from_database, product_from_parser, link: str) -> bool:
        product_change_status = False
        reply_string = messages.scheduler_parse_string_start.format(product_from_parser["title"], link)
        
        for product_key in product_from_parser:
            if product_key in ("priceCur", "priceWithDiscount", "priceSrp", "isHidden"):
                if product_from_parser[product_key] != product_from_database[product_key]:
                    print("change happened")
                    product_change_status = True

                    field = FIELDS.get(product_key)

                    if not field:
                        continue

                    key = field.display_name
                    key_value_database = field.format_func(product_from_database[product_key])
                    key_value_parser = field.format_func(product_from_parser[product_key])

                    if field.unit and product_key != "isHidden":
                        key_value_database += f" {field.unit}"
                        key_value_parser += f" {field.unit}"


                    reply_string += messages.scheduler_parse_string_add.format(key, key_value_database, key_value_parser)
                    self.db.update("url", link, product_key, product_from_parser[product_key])

        
        if product_change_status:
            print(f"➕ product has changed")
            self.increase_products_tracked()
            self.bot.send_message(chat_id, text=reply_string)
            sleep(self.SLEEP_TIME)
        else:
            print(f"➖ product has not changed")
        
        return product_change_status


    def increase_products_tracked(self) -> None:
        products_tracked = self.db.get_products_tracked_stats()
        self.db.update_one_document(collection_name=DB_COLLECTIONS.stats, key=STATS_DOCUMENT.products_tracked, value=products_tracked+1)


    def _notify_final_status(self, chat_id: int, all_products_change_status: bool) -> None:
        if not all_products_change_status:
            self.bot.send_message(chat_id, text=messages.scheduler_parse_string_no_changes)
            sleep(self.SLEEP_TIME)

        else:
            self.bot.send_message(chat_id, text=messages.parse_final)
            sleep(self.SLEEP_TIME)

        
    def save_time(self, time: list[int]):
        """ saves time to DB """
        self.db.update_one_document(key="parse_time", value=time)


    def format_minutes(self, minutes: int) -> str:
        """Formats minutes as a 2-digit string (e.g. 0 → '00', 5 → '05')"""
        return f"{minutes:02}"


    def convert_time(self, time: str = "") -> list[int] | list[None]:
        """ converts string into list of integers """
        if ":" in time:
            return list(map(int, time.split(":")))
        return [None, None] 


    def get_parse_time(self) -> str:
        hours, minutes = self.db.get_parse_time()
        minutes = self.format_minutes(minutes)
        return f"{hours}:{minutes}"
    
    def count_cost_of_work(self) -> int:
        COST_OF_WORK = 100 # uah
        products_tracked = self.db.get_products_tracked_stats()
        hours_of_work = products_tracked // 2
        return hours_of_work * COST_OF_WORK
    

    def get_info(self, message: Message):
        products_count = self.db.get_products_count()
        parse_time = self.get_parse_time()
        products_tracked = self.db.get_products_tracked_stats()
        
        cost_of_work = self.count_cost_of_work()
        
        info_message = messages.info_string.format(products_count, parse_time, products_tracked, cost_of_work)

        self.bot.send_message(message.chat.id, info_message, parse_mode="Markdown")

    def handle_long_messages(self, message_text: str, chat_id: int) -> None:
        if len(message_text) > 4096:
            for i in range(0, len(message_text), 4096):
                self.bot.send_message(chat_id, message_text[i:i+4096], parse_mode=ParseMode.markdown)
        else:
            self.bot.send_message(chat_id, message_text, parse_mode=ParseMode.markdown)


    def parse_csv(self, chat_id: int = FALLBACK_CHAT_ID):
        self.bot.send_message(chat_id=chat_id, text=self._messages.parse_csv_start)

        length = self.csv_parser.count_products()
        self.bot.send_message(chat_id=chat_id, text=self._messages.parse_csv_count.format(length))
         
        #? if new products found..
        self.show_new_added_csv_products(chat_id=chat_id)
        self.show_deleted_csv_products(chat_id=chat_id)
        self.show_changed_products(chat_id=chat_id)
        
        #? send message depending on updateResult
        updateResults = self.csv_parser.save_csv_products()
        
        if updateResults.upserted == 0 and updateResults.modified == 0 and updateResults.deleted == 0:
            self.bot.send_message(chat_id=chat_id, text=self._messages.parse_csv_not_changed)
        
        else:            
            self.bot.send_message(chat_id=chat_id, text=self._messages.parse_csv_products_changed.format(updateResults.upserted,updateResults.modified,updateResults.deleted), parse_mode=ParseMode.markdown)
        
        
    def show_new_added_csv_products(self, chat_id: int = FALLBACK_CHAT_ID):
        #? show added products
        new_products: list[CSVProduct] = self.csv_parser.get_new_added_products()
        
        if new_products:
            message_text = messages.parse_csv_new_added_title
            
            for product in new_products:
                message_text += messages.parse_csv_new_added_product.format(product.title, product.price)
                    
            self.handle_long_messages(message_text=message_text, chat_id=chat_id)
        
        
    def show_deleted_csv_products(self, chat_id: int = FALLBACK_CHAT_ID):
        #? show added products
        removed_products_from_csv: list[CSVProduct] = self.csv_parser.get_removed_products()
        
        if removed_products_from_csv:
            message_text = messages.parse_csv_removed_products_title
            
            for product in removed_products_from_csv:
                message_text += messages.parse_csv_removed_product.format(product.title, product.price)
                
            self.handle_long_messages(message_text=message_text, chat_id=chat_id)
        
        
    def show_changed_products(self, chat_id: int = FALLBACK_CHAT_ID):
        changed_products_from_csv: list[ChangedCSVProduct] = self.csv_parser.get_changed_products()
        
        if changed_products_from_csv:
            message_text = messages.parse_csv_changed_products_title
            
            for product in changed_products_from_csv:
                print("🐍 changed product",product)
                
                message_text += messages.parse_csv_changed_product_title.format(product.oldTitle)
                # print("🐍 message_text",message_text)
                
                #? price change
                if product.newPrice:
                    price_sign = "🔼"
                    price_text = messages.parse_csv_changed_price_up
                    
                    if product.newPrice < product.oldPrice:
                        price_sign = "🔽"
                        price_text = messages.parse_csv_changed_price_down

                    message_text += messages.parse_csv_changed_product_price_change.format(price_sign, price_text, int(product.oldPrice), int(product.newPrice))
                    
                #? availability change
                if product.newIsAvailable is not None:
                    # print("🐍 product.newIsAvailable changed: ",product.newIsAvailable)
                    new_availability_sign = self.get_availability_sign(product.newIsAvailable)
                    availability_text = self.get_availability_text(product.newIsAvailable)
                    message_text += messages.parse_csv_changed_product_availability_change.format(new_availability_sign, availability_text)
                
                #? title change (rare, stil possible)
                if product.newTitle:
                    message_text += messages.parse_csv_changed_product_title_change.format(product.oldTitle, product.newTitle)
                    # print("🐍 message_text",message_text)
                    
                message_text += messages.parse_csv_changed_product_product_code.format(product.product_code)
                message_text += "\n"
        
            self.handle_long_messages(message_text=message_text, chat_id=chat_id)
    
    def get_availability_sign(self, value: bool) -> str:
        return "❌" if value==False else "✅"
    
    def get_availability_text(self, value: bool) -> str:
        return "Товар знятий з продажу" if value==False else "Товар знову в наявностi"
    
    def get_chat_id_or_fallback(self, message: Message) -> int:
        chat_id = FALLBACK_CHAT_ID
        
        if message:
            chat_id = message.chat.id
        
        return chat_id