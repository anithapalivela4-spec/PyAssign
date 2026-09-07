from abc import ABC, abstractmethod

class FileProcessor(ABC):

    @abstractmethod
    def read(self):
        pass

    @abstractmethod
    def write(self):
        pass


class PDFFile(FileProcessor):
    def read(self):
        print("Reading PDF")

    def write(self):
        print("Writing PDF")


class ExcelFile(FileProcessor):
    def read(self):
        print("Reading Excel")

    def write(self):
        print("Writing Excel")


files = [PDFFile(), ExcelFile()]

for file in files:
    file.read()
    file.write()