from dataclasses import dataclass, field
from abc import ABC, abstractmethod


@dataclass
class AbstractDatabase(ABC):
    _token: str = ""

    @abstractmethod
    def __post_init__(self):
        self.connect()

    @abstractmethod
    def connect(self):
        pass

    @abstractmethod
    def get(self):
        """Get a single record"""
        pass

    @abstractmethod
    def all(self):
        """Get all records"""
        pass

    @abstractmethod
    def create(self, data):
        """Set the db data"""
        pass

    @abstractmethod
    def update(self, data):
        """Update the db data"""
        pass

    @abstractmethod
    def delete(self, data):
        """Delete the db data"""
        pass

    @abstractmethod
    def exists(self, data):
        """Check if the db data exists"""
        pass

    @abstractmethod
    def count(self, data):
        """Count the db data"""
        pass
