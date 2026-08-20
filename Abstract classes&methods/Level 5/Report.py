from abc import ABC, abstractmethod

class Report(ABC):

    def __init__(self, name):
        self.name = name

    @abstractmethod
    def generate(self):
        pass

    def display_report_info(self):
        print("Report:", self.name)


class PDFReport(Report):

    def generate(self):
        print("PDF Report Generated")


class ExcelReport(Report):

    def generate(self):
        print("Excel Report Generated")


pdf = PDFReport("Sales Report")
excel = ExcelReport("Employee Report")

pdf.generate()
pdf.display_report_info()

excel.generate()
excel.display_report_info()