from typing import TypedDict
from dataclasses import dataclass


# class UserT(TypedDict):
#     real_name: str
    
#     first_name: str 
#     username: str
    
#     user_id: int
#     chat_id: int

#     access_level: str

#     joined_at: str
    
#     payment_amount: int
#     payment_status: bool
    
#     max_lessons: int
#     done_lessons: int
#     lessons_left: int
    
#     stats: dict


@dataclass
class UserScheme:
    first_name: str = "first_name" 
    username: str = "username"
    
    user_id: str = "user_id"
    chat_id: str = "chat_id"

    access_level: str = "access_level"
    joined_at: str = "joined_at"
    
    language: str = "language"
    is_premium: str = "is_premium"
    last_seen: str = "last_seen"
    

@dataclass
class StudentScheme(UserScheme):
    real_name: str = "real_name"
    
    payment_amount: str = "payment_amount"
    payment_status: str = "payment_status"
    
    max_lessons: str = "max_lessons"
    done_lessons: str = "done_lessons"
    lessons_left: str = "lessons_left"
    
    stats: str = "stats"
    
