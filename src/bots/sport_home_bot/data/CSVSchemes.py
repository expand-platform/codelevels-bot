from dataclasses import dataclass

@dataclass
class CSVProductScheme:
    _id: str = "_id"
    title: str = "title"
    price: str = "price"
    product_code: str = "product_code"
    isAvailable: str = "isAvailable"

@dataclass
class GenerationFitnessSheetScheme:
    _id: str = "код"
    product_code: str = "код"
    title: str = "назва"
    price: str = "UAH"
    isAvailable: str = "наявність"

@dataclass
class CSVProduct:
    _id: str 
    product_code: str #? вместо id - уникальный артикул
    title: str 
    price: str 
    isAvailable: bool 
    
@dataclass
class CSVUpdateResult:
    upserted: int 
    modified: int 
    deleted: int 