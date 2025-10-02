from os import environ
from apscheduler.schedulers.background import BackgroundScheduler

#? telebot
from telebot import TeleBot
from telebot.types import Message, BotCommand
from telebot.custom_filters import StateFilter, IsDigitFilter, TextMatchFilter
from telebot.states.sync.middleware import StateMiddleware

#? engine
from bot_engine.data.Users import *


#? modules
from bots.sport_home_bot.bot.Filters import SimpleAccessLevelFilter
from bots.sport_home_bot.bot.helpers import HandlerHelpers
from bots.sport_home_bot.data.Bot import ParseMode
from bots.sport_home_bot.data.CSVSchemes import CSVProduct
from bots.sport_home_bot.database.mongodb import Database
from bots.sport_home_bot.bot.Exceptions import ExceptionHandler

#? parsers
from bots.sport_home_bot.parser.CSVParser import CSVParser
from bots.sport_home_bot.parser.zelart_parser import PrestaShopScraper

#? data
from bots.sport_home_bot.data.messages import messages
from bots.sport_home_bot.bot.Commands import bot_commands
from bots.sport_home_bot.data.BotConfig import constant_variables


IS_DEBUG = True


class Handlers:
    def __init__(self, bot: TeleBot, database: Database, helpers: HandlerHelpers, scheduler: BackgroundScheduler, parser: PrestaShopScraper, csv_parser: CSVParser):
        self.messages = messages
        
        self.bot = bot
        self.db = database
        self.helpers = helpers

        self.scheduler = scheduler
        self.parser = parser
        self.csv_parser = csv_parser

        self.access_levels = [AccessLevel.USER, AccessLevel.ADMIN, AccessLevel.SUPER_ADMIN]


    def setup_command_handlers(self):
        self._setup_start_handler()
        self._add_product_command_chain()
        self._set_time_command_chain()
        self._remove_product_command_chain()
        self._setup_parse_handler()
        self._setup_info_handler()
        self._setup_menu_handler()
        self._parse_csv_products()


    def _setup_start_handler(self):
        @self.bot.message_handler(commands=[bot_commands.start.name], access_level=self.access_levels)
        def send_welcome(message: Message):
            """ creates user with USER access_level """
            user = {
                "chat_id": message.from_user.id,
                "username": message.from_user.username,
                "access_level": AccessLevel.USER
            }

            self.db.insert_user(user)

            self.bot.send_message(message.from_user.id, self.messages.start.format(constant_variables["ZELART_WEBSITE"]))
            self.helpers.get_info(message)
    


    def _add_product_command_chain(self):
        access_levels = [AccessLevel.USER, AccessLevel.ADMIN, AccessLevel.SUPER_ADMIN]
        @self.bot.message_handler(commands=[bot_commands.add_product.name], access_level=self.access_levels) 
        def add_product(message: Message):
            """ first step of adding product """
            self.bot.send_message(message.from_user.id, self.messages.add_product_first_step.format(constant_variables["ZELART_WEBSITE"]))
            self.bot.register_next_step_handler(message, process_parse_link)

        def process_parse_link(message: Message):
            """ second step of adding product """
            try:
                link = message.text
                product = self.parser.scrape_product(link)

                if isinstance(product, str) or product is None:
                    self.bot.send_message(message.from_user.id, messages.parse_product_not_found)
                    return

                self.db.insert_product(product)

                if product["isHidden"] == True:
                    stock = "Немає в наявності"
                elif product["isHidden"] == False:
                    stock = "Є в наявності"

                discount_string = ""
                if product["priceCur"] != product["priceWithDiscount"]:
                    discount_string = self.messages.optional_discount_string.format(product["priceWithDiscount"])
                
                self.bot.send_message(message.from_user.id, self.messages.add_product_second_step.format(link, product["title"], product["priceCur"], discount_string, product["priceSrp"], stock))

            except:
                self.bot.send_message(message.from_user.id, self.messages.add_product_second_step_fail)


    def _set_time_command_chain(self):
        access_levels = [AccessLevel.USER, AccessLevel.ADMIN, AccessLevel.SUPER_ADMIN]
        @self.bot.message_handler(commands=[bot_commands.set_time.name], access_level=self.access_levels)
        def set_time(message: Message):
            """ first step of setting time """
            parse_time = self.helpers.get_parse_time()
            
            self.bot.send_message(message.from_user.id, self.messages.set_time_first_step.format(parse_time))
            self.bot.register_next_step_handler(message, set_time_second_step)

        def set_time_second_step(message: Message) -> None:
            """ sets check time from given message """
            time: str = message.text
            hour, minutes = self.helpers.convert_time(time)
            #? print("🐍 hour / minutes: ",hour, minutes)
            self.helpers.save_time([hour, minutes])

            if hour is None or minutes is None:
                self.bot.send_message(message.chat.id, self.messages.set_time_second_step_fail)
            else: 
                self.helpers.schedule_parse_time(hour, minutes)
                minutes = self.helpers.format_minutes(minutes)

                self.bot.send_message(message.chat.id, self.messages.set_time_second_step_success.format(hour, minutes))


    def _remove_product_command_chain(self):
        @self.bot.message_handler(commands=[bot_commands.remove_product.name], access_level=self.access_levels)
        def remove_product(message: Message):
            """ first step of removing product """
            self.bot.send_message(message.from_user.id, self.messages.remove_product_first_step)
            self.bot.register_next_step_handler(message, remove_product_second_step)

        def remove_product_second_step(message: Message):
            """ second step of removing product """
            link = message.text
            result = self.db.remove_product_by_url(url=link)
            
            if result:
                self.bot.send_message(message.chat.id, self.messages.remove_product_second_step_success.format(link))

            else:
                print(f"Can't delete the product by the link: {link}")
                self.bot.send_message(message.chat.id, self.messages.remove_product_second_step_fail)


    def _setup_parse_handler(self):
        @self.bot.message_handler(commands=[bot_commands.parse.name], access_level=self.access_levels)
        def parse(message: Message):
            self.helpers.parse_products(chat_id=message.chat.id)


    def _setup_info_handler(self):
        @self.bot.message_handler(commands=[bot_commands.info.name], access_level=self.access_levels)
        def get_info(message: Message):
            self.bot.send_message(message.from_user.id, self.messages.info)
            self.helpers.get_info(message)


    def _setup_menu_handler(self):
        @self.bot.message_handler(commands=[bot_commands.menu.name], access_level=self.access_levels)
        def get_help(message: Message):
            self.bot.send_message(message.from_user.id, self.messages.help)
            
    
            
    def _parse_csv_products(self):
        @self.bot.message_handler(commands=[bot_commands.parse_csv.name], access_level=self.access_levels)
        def check_csv(message: Message):
            """ creates user with USER access_level """
            self.bot.send_message(message.from_user.id, self.messages.parse_csv_start)

            length = self.csv_parser.count_products()
            self.bot.send_message(message.from_user.id, self.messages.parse_csv_count.format(length))
            
            #? if new products found..
            self.helpers.show_new_added_csv_products(message=message)
            self.helpers.show_deleted_csv_products(message=message)
            self.helpers.show_changed_products(message=message)
                
            
            #? send message depending on updateResult
            updateResults = self.csv_parser.save_csv_products()
            
            if updateResults.upserted == 0 and updateResults.modified == 0 and updateResults.deleted == 0:
                self.bot.send_message(message.from_user.id, self.messages.parse_csv_not_changed)
            
            else:            
                self.bot.send_message(message.from_user.id, self.messages.parse_csv_products_changed.format(updateResults.upserted,updateResults.modified,updateResults.deleted), parse_mode=ParseMode.markdown)
            
            