from dataclasses import dataclass, field

from engine.utils.Dotenv import dotenv

from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from sqlalchemy.engine import Engine, Connection

from engine.database.AbstractDatabase import AbstractDatabase


@dataclass
class PostgresDatabase(AbstractDatabase):
    _token: str = dotenv.get("DATABASE_TOKEN")
    _engine: Engine = field(init=False)
    _connection: Connection = field(init=False)

    def __post_init__(self):
        self.connect()

    def connect(self):
        self._engine = create_engine(self._token, echo=True)
        self._base = declarative_base()

        self._base.metadata.create_all(self._engine)

        self._session_local = sessionmaker(bind=self._engine)
        self._session = self._session_local()

    def get(self):
        """Get a single record"""
        pass

    def all(self):
        """Get all records"""
        pass

    def create(self, data):
        """Set the db data"""
        pass

    def update(self, data):
        """Update the db data"""
        pass

    def delete(self, data):
        """Delete the db data"""
        pass

    def exists(self, data):
        """Check if the db data exists"""
        pass

    def count(self, data):
        """Count the db data"""
        pass
