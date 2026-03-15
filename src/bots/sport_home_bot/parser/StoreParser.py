import requests
from typing import Optional
from dataclasses import dataclass, field

from bs4 import BeautifulSoup
from pymongo import UpdateOne

from bots.sport_home_bot.data.StoreSchemes import WebsiteProduct, WebsiteProductScheme
from bots.sport_home_bot.data.websites import WEBSITES
from bots.sport_home_bot.database.mongodb import Database


# ? data
from bots.sport_home_bot.data.messages import messages

# ? components
from bots.sport_home_bot.bot.Bot import Bot
from bots.sport_home_bot.database.mongodb import Database


# Universal store parser
# Inspired by CSVParser
@dataclass
class StoreParser:
    # bot: Bot
    database: Database
    store_name: str

    # _db_products: list[DB_DATA] = field(default_factory=list)
    _db_products: list = field(default_factory=list)
    _existing_products: list = field(default_factory=list)
    
    def remove_query_parameters(self, link: str) -> str:
        """ removes query parameters from a given link """
        if '?' in link:
            return link.split('?', 1)[0]
        return link

    def parse_product_data(self, link: str, website_name: str) -> WebsiteProduct | None:
        # parse the product depending on a given website using BS4
        document = {}
        
        if "?" in link:
            print(f"⚠️ Link contains query parameters, removing them for consistent parsing: {link}")
            link = self.remove_query_parameters(link)

        availability_text = "Є в наявності"
        availability_text_ru = "В наличии"
        absense_text = "Немає в наявності"
        absense_text_ru = "Нет в наличии"

        # scrape a link using BS4 and return a product document
        if website_name == WEBSITES.GYMBEAM:
            availability_text = "В наявності"
            gymbeam_title_suffix = "| GymBeam.ua"
            gymbeam_page_product_title_suffix = "- GymBeam"
            product_selector = "button[data-test='pdp-product-name']"
            price_selector = "span[data-test='hp-bestsellers-price']"

            html = requests.get(link).text

            if not html:
                print(f"🔴 No product found for this link: {link}")
                return None

            soup = BeautifulSoup(html, "html.parser")

            button_with_title = soup.select_one(product_selector)
            product_title_from_page = (
                button_with_title.get_text(strip=True)
                .removesuffix(gymbeam_page_product_title_suffix)
                .strip()
                if button_with_title
                else None
            )
            product_title_from_title = (
                soup.title.string.strip().removesuffix(gymbeam_title_suffix).strip()
                if soup.title
                else None
            )

            product_title = product_title_from_page or product_title_from_title or None
            print("Parsed product title:", product_title)

            if product_title is None:
                print(f"🔴 Could not parse product title for link: {link}")
                return None

            price_element = soup.select_one(price_selector)
            product_price_from_page = (
                price_element.get_text(strip=True) if price_element else None
            )
            product_price = (
                float(
                    product_price_from_page.replace("грн", "")
                    .replace(" ", "")
                    .replace(",", ".")
                    .strip()
                )
                if product_price_from_page
                else None
            )

            print("Parsed product price:", product_price)

            if product_price is None:
                print(f"🔴 Could not parse product price for link: {link}")
                return None

            availability_span = soup.find("span", string=availability_text)
            availability_span_ru = soup.find("span", string=availability_text_ru)
            absense_span = soup.find("span", string=absense_text)
            absense_span_ru = soup.find("span", string=absense_text_ru)
            
            is_available = bool(availability_span or availability_span_ru)

            if availability_span is None and availability_span_ru is None:
                print(f"🔴 Product is not in stock: {link}")
                is_available = False
                
            print("🐍 parse_product_data ~ is_available: ",is_available)

            if (
                product_title
                and product_price
            ):
                return WebsiteProduct(
                    title=product_title,
                    price=product_price,
                    is_available=is_available,
                    url=link,
                )

    def add_product_to_db(self, collection_name: str, document: WebsiteProduct):
        """Adds a product to the database using the given link."""
        self.database.add_to_collection(
            collection_name=collection_name, document=document
        )

    def does_product_exist_in_db(self, link: str) -> bool:
        """Checks if a product with the given link already exists in the database."""
        existing_product = self.database.find_document(
            collection_name=self.store_name, key=WebsiteProductScheme.url, value=link
        )
        return existing_product is not None

    def delete_product(self, link: str) -> bool:
        """Deletes a product from the database using the given link."""
        result = self.database.remove_from_collection(
            collection_name=self.store_name, key=WebsiteProductScheme.url, value=link
        )
        return result

    def bulk_update_products(self, changed_products: list[WebsiteProduct]):
        """
        Bulk update price and availability for changed products in the database.
        Each WebsiteProduct in changed_products should have .url, .price, .is_available
        """
        update_operations = []

        for product in changed_products:
            update_data = {}
            if hasattr(product, "price"):
                update_data[WebsiteProductScheme.price] = product.price
            if hasattr(product, "is_available"):
                update_data[WebsiteProductScheme.is_available] = product.is_available
            if update_data:
                update_operations.append(
                    UpdateOne(
                        filter={WebsiteProductScheme.url: product.url},
                        update={"$set": update_data},
                    )
                )
        if update_operations:
            result = self.database.db.get_collection(self.store_name).bulk_write(
                update_operations, ordered=False
            )
            print(f"🟢 Bulk update complete: {result.modified_count} products updated.")
            return result.modified_count
        return 0

    def count_products(self) -> int:
        return self.database.count_documents(collection_name=self.store_name)

    def transform_availability(self, plain_text: str) -> None:
        pass

    def get_db_products(self) -> list:
        pass

    def get_changed_product_ids(self):
        pass

    def get_added_products(self) -> list:
        pass

    def get_removed_products(self) -> list:
        pass

    def save_changed_products(self):
        pass

    def find_changed_products(self) -> list[WebsiteProduct]:
        """
        Fetch products from the database (website.gymbeam collection),
        parse their current state from the website, and compare for changes.
        Returns a list of WebsiteProduct objects that have changed.
        """
        db_products = self.database.get(collection_name=WEBSITES.GYMBEAM)
        changed_products = []

        for db_product in db_products:
            url = db_product.get(WebsiteProductScheme.url)
            if not url:
                continue

            # Parse current product data from website
            current_product = self.parse_product_data(url, WEBSITES.GYMBEAM)
            if current_product is None:
                continue

            # Compare fields
            title_changed = (
                db_product.get(WebsiteProductScheme.title) != current_product.title
            )
            price_changed = int(db_product.get(WebsiteProductScheme.price, 0)) != int(
                current_product.price
            )
            availability_changed = bool(
                db_product.get(WebsiteProductScheme.is_available, True)
            ) != bool(current_product.is_available)

            if title_changed or price_changed or availability_changed:
                changed_products.append(current_product)

        return changed_products
