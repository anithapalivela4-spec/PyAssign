from abc import ABC, abstractmethod


# Abstract class
class FileHandler(ABC):

    def __init__(self, filename):
        self.filename = filename

    @abstractmethod
    def read(self):
        pass

    def display_file(self):
        print("File:", self.filename)


# PDF File
class PDFHandler(FileHandler):

    def read(self):
        print("Reading PDF file")


# CSV File
class CSVHandler(FileHandler):

    def read(self):
        print("Reading CSV file")


# Excel File
class ExcelHandler(FileHandler):

    def read(self):
        print("Reading Excel file")


# JSON File
class JSONHandler(FileHandler):

    def read(self):
        print("Reading JSON file")


# Create objects
files = [
    PDFHandler("document.pdf"),
    CSVHandler("data.csv"),
    ExcelHandler("report.xlsx"),
    JSONHandler("data.json")
]


# Polymorphism
for file in files:
    file.display_file()
    file.read()
    print()