import pandas as pd
from dataclasses import dataclass, field

from pymongo import UpdateOne

#? bot
from bots.sport_home_bot.bot.Bot import Bot
from bots.sport_home_bot.data.CSVSchemes import CSVProduct, CSVProductDict, CSVProductScheme, CSVUpdateResult, ChangedCSVProduct, GenerationFitnessSheetScheme
from bots.sport_home_bot.database.mongodb import Database

CSV_URL_PRODUCTION = "https://docs.google.com/spreadsheets/d/1JQL90E3yQBiQNYnaqVEURHuOi6R_OHGfmQaOJ6nqWzI/export?format=csv&gid=0"
CSV_URL_TEST = "https://docs.google.com/spreadsheets/d/1TLyVI2qzSs49nRHzQDAMYOl48DuexyqOkQf3kIlgKZs/export?format=csv&gid=0"


@dataclass
class CSVParser:
    url: str
    bot: Bot
    database: Database
    
    _existing_csv_products: list[CSVProductDict] = field(init=False)
    _new_csv_products: list[CSVProductDict] = field(init=False)
    _new_added_products: list[CSVProduct] = field(init=False)
    
    
    def __post_init__(self):
        self._existing_csv_products = []
        self._new_csv_products = []
        self._new_added_products = []
    
    
    def get_products_from_csv(self, header: int = 1) -> list[dict]:
        dataframe = pd.read_csv(self.url, header=header)
        self._new_csv_products = dataframe.to_dict(orient="records")
        
        # print("🐍 dataframe",dataframe)
        # print("🐍 first 2 dict_records",self._dict_records[0:2])
        return self._new_csv_products
    
    
    def count_products(self) -> int:
        # print("csv len: ", len(self.read_csv_products()))
        return len(self.get_products_from_csv())
    
    def get_availability(self, plain_text: str) -> bool:
        if plain_text == "є в наявності" or plain_text == "Є в наявності":
            return True
        else:
            return False

    def transform_dict(self, dict: dict) -> CSVProduct:
        # print("🐍 dict: ", dict)

        isAvailable = self.get_availability(
            dict[GenerationFitnessSheetScheme.isAvailable]
        )

        return CSVProduct(
            _id=str(dict[GenerationFitnessSheetScheme.product_code]),
            product_code=str(dict[GenerationFitnessSheetScheme.product_code]),
            title=dict[GenerationFitnessSheetScheme.title],
            price=str(dict[GenerationFitnessSheetScheme.price]),
            isAvailable=isAvailable,
        )
    
    def get_existing_csv_products(self):
        self._existing_csv_products = list(self.database.csv_products_collection.find({}))
        return self._existing_csv_products

    def get_new_added_products(self) -> list[CSVProduct]:
        self.get_existing_csv_products()
        self.get_products_from_csv()
        
        existing_ids = { product[CSVProductScheme._id] for product in self._existing_csv_products }
        ids_from_csv = { str(product[GenerationFitnessSheetScheme._id]) for product in self._new_csv_products }

        new_product_ids = ids_from_csv - existing_ids  # set difference
        print("🐍 new_products added", len(new_product_ids))
            
        # Собираем данные о новых продуктах
        new_products: list[CSVProduct] = []
        
        for product in self._new_csv_products:
            product_id = str(product[GenerationFitnessSheetScheme._id])
            
            if product_id in new_product_ids:
                new_products.append(CSVProduct(
                    _id=str(product_id),
                    title=product[GenerationFitnessSheetScheme.title],
                    price=str(product[GenerationFitnessSheetScheme.price]),
                    product_code=product_id,
                    isAvailable=self.get_availability(product[GenerationFitnessSheetScheme.isAvailable])
                ))
        
        print("🐍 new_products details: ", new_products)
        
        return new_products
    
    
    def get_removed_products(self) -> list[CSVProduct]:
        self.get_existing_csv_products()
        self.get_products_from_csv()

        existing_ids = {product[CSVProductScheme._id] for product in self._existing_csv_products}
        ids_from_csv = {str(product[GenerationFitnessSheetScheme._id]) for product in self._new_csv_products}

        removed_product_ids = existing_ids - ids_from_csv  # set difference
        print("🐍 removed_products count:", len(removed_product_ids))

        removed_products: list[CSVProduct] = []

        for product in self._existing_csv_products:
            product_id = str(product[CSVProductScheme._id])

            if product_id in removed_product_ids:
                removed_products.append(CSVProduct(
                    _id=str(product_id),
                    title=product[CSVProductScheme.title],
                    price=str(product[CSVProductScheme.price]),
                    product_code=product_id,
                    isAvailable=self.get_availability(product[CSVProductScheme.isAvailable])
                ))

        print("🐍 removed_products details:", removed_products)

        return removed_products

        
  
    def save_csv_products(self) -> CSVUpdateResult:
        unique_field = GenerationFitnessSheetScheme.product_code
        updateOperations = []
        ids_in_csv = []
        
        changes = []

        for row in self._new_csv_products:
            doc_id = str(row[unique_field])
            ids_in_csv.append(doc_id)

            #! Transform row to valid object (dict with Scheme keys, not cyrillic  words)
            csv_product = self.transform_dict(row)

            # Обновляем или вставляем
            updateOperations.append(
                UpdateOne(
                    filter={"_id": doc_id},
                    update={
                        "$set": {
                            "product_code": csv_product.product_code,
                            "title": csv_product.title,
                            "price": csv_product.price,
                            "isAvailable": csv_product.isAvailable,
                        }
                    },
                    upsert=True,
                )
            )

        print(f"ops number: {len(updateOperations)}")
        print(f"ids_in_csv number: {len(ids_in_csv)}")

        # print(f"ops example: {updateOperations[0:2]}")
        # print(f"ids_in_csv example: {ids_in_csv[0:2]}")

        if updateOperations:
            result = self.database.csv_products_collection.bulk_write(updateOperations)
            print(f"Upserted: {result.upserted_count}, Modified: {result.modified_count}")

        # Удаляем товары, которых нет в CSV
        deleted = self.database.csv_products_collection.delete_many({"_id": {"$nin": ids_in_csv}})
        print(f"Deleted: {deleted.deleted_count}")
        
        return CSVUpdateResult(
            upserted=result.upserted_count,
            modified=result.modified_count,
            deleted=deleted.deleted_count
        )
        
    def get_changed_products(self) -> list[ChangedCSVProduct]:
        self.get_existing_csv_products()
        self.get_products_from_csv()

        # словарь для быстрого доступа по id
        existing_map: CSVProductDict = {str(p[CSVProductScheme._id]): p for p in self._existing_csv_products}
        changed_products: list[ChangedCSVProduct] = []

        for product in self._new_csv_products:
            product_id = str(product[GenerationFitnessSheetScheme._id])
            
            if product_id in existing_map:
                oldProduct = existing_map[product_id]

                new_title = product[GenerationFitnessSheetScheme.title]
                new_price = str(product[GenerationFitnessSheetScheme.price])
                new_available = self.get_availability(product[GenerationFitnessSheetScheme.isAvailable])

                if (oldProduct[CSVProductScheme.title] != new_title 
                    or oldProduct[CSVProductScheme.price] != new_price
                    or oldProduct[CSVProductScheme.isAvailable] != new_available
                ):
                    changed_product = ChangedCSVProduct(
                        _id=product_id, 
                        product_code=product_id,
                        oldTitle=oldProduct[CSVProductScheme.title],
                        oldPrice=self.normalize_price(oldProduct[CSVProductScheme.price]),
                        oldIsAvailable=oldProduct[CSVProductScheme.isAvailable]
                    )
                    # print("🐍 changed_product (init)",changed_product)
                
                    # сравниваем поля
                    if (oldProduct[CSVProductScheme.title] != new_title):
                        changed_product.newTitle = new_title
                        # print("🐍 changed_product (title)",changed_product)
                    
                    if (oldProduct[CSVProductScheme.price] != new_price):
                        changed_product.newPrice = self.normalize_price(new_price) 
                        # print("🐍 changed_product (price)",changed_product)
                    
                    if (oldProduct[CSVProductScheme.isAvailable] != new_available):
                        changed_product.newIsAvailable = new_available
                        # print("🐍 changed_product (isavailable)",changed_product)
                        
                    # print("🐍 changed_product (finish)",changed_product)
                    changed_products.append(changed_product)

        print("🐍 changed_products count:", len(changed_products))
        # print("🐍 changed_products details:", changed_products)

        return changed_products

    def normalize_price(self, value: str | int | float) -> float:
        """
        Приводит цену к float.
        Поддерживает:
        - строки с ',' и '.'
        - int и float
        """
        if isinstance(value, (int, float)):
            return float(value)
        
        if isinstance(value, str):
            # Убираем пробелы, заменяем запятую на точку
            cleaned = value.strip().replace(",", ".")
            try:
                return float(cleaned)
            except ValueError:
                raise ValueError(f"Невозможно преобразовать '{value}' в число")

        raise TypeError(f"Неподдерживаемый тип: {type(value)}")
