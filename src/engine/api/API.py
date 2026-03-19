from dataclasses import dataclass, field
from abc import ABC, abstractmethod


@dataclass
class AbstractAPI(ABC):
    """abstract class for API clients"""
    enpdoints: dict = field(default_factory=dict)

    @abstractmethod
    def connect(self, *args, **kwargs):
        """ connect user to an API, if needed """
        pass
