from dataclasses import dataclass
from engine.handlers.BaseTextInputListener import BaseTextInputListener

from bot.api.DjangoAPI import DjangoAPI, django_api

@dataclass
class TextInputListener(BaseTextInputListener):
    api_client = django_api    