from abc import ABC, abstractmethod

class Database(ABC):

    @abstractmethod
    def connect(self):
        pass

    @abstractmethod
    def insert(self):
        pass

    @abstractmethod
    def close(self):
        pass


class MySQL(Database):
    def connect(self):
        print("MySQL connected")

    def insert(self):
        print("Data inserted into MySQL")

    def close(self):
        print("MySQL connection closed")


class SQLite(Database):
    def connect(self):
        print("SQLite connected")

    def insert(self):
        print("Data inserted into SQLite")

    def close(self):
        print("SQLite connection closed")


databases = [MySQL(), SQLite()]

for db in databases:
    db.connect()
    db.insert()
    db.close()