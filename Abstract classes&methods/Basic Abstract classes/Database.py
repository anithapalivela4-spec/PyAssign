from abc import ABC, abstractmethod

class Database(ABC):

    @abstractmethod
    def connect(self):
        pass


class MySQLDatabase(Database):

    def connect(self):
        print("Connected to MySQL")


class PostgreSQLDatabase(Database):

    def connect(self):
        print("Connected to PostgreSQL")


mysql = MySQLDatabase()
postgresql = PostgreSQLDatabase()

mysql.connect()
postgresql.connect()