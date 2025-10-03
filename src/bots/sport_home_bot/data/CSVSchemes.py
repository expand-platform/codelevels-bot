from dataclasses import dataclass
from typing import Optional, TypedDict

class CSVProductDict(TypedDict):
    _id: str 
    product_code: str 
    title: str 
    price: str 
    isAvailable: bool 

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
    product_code: str 
    title: str 
    price: str 
    isAvailable: bool 

@dataclass
class ChangedCSVProduct:
    _id: str 
    product_code: str

    oldTitle: str 
    oldPrice: float 
    oldIsAvailable: bool 

    newTitle: Optional[str] = None 
    newPrice: Optional[float] = None 
    newIsAvailable: Optional[bool] = None 

@dataclass
class ChangedCSVProductScheme:
    _id: str = "_id"
    product_code: str = "product_code"

    oldTitle: str = "oldTitle" 
    oldPrice: str = "oldPrice" 
    oldIsAvailable: str = "oldIsAvailable" 

    newTitle: str = "newTitle" 
    newPrice: str = "newPrice" 
    newIsAvailable: str = "newIsAvailable" 

@dataclass
class ChangedCSVProductData:
    title: Optional[str] = None 
    price: Optional[str] = None 
    isAvailable: Optional[bool] = None 
    
@dataclass
class CSVUpdateResult:
    upserted: int 
    modified: int 
    deleted: int 