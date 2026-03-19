from engine.api.API import AbstractAPI
from dataclasses import dataclass

from bot.data.endpoints import DJANGO_ENDPOINTS

#! Left here (development of API to connect to django)

@dataclass
class DjangoAPI(AbstractAPI):
    enpdoints: dict = DJANGO_ENDPOINTS.__dict__

    def connect(self):
        """ connect to django backend, sends token and gets user data to recognize the user"""
        pass