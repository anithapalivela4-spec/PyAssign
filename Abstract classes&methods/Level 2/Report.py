from abc import ABC, abstractmethod

class Report(ABC):

    @abstractmethod
    def generate(self):
        pass

    @abstractmethod
    def export(self):
        pass


class PDFReport(Report):

    def generate(self):
        print("PDF Report Generated")

    def export(self):
        print("PDF Report Exported")


class ExcelReport(Report):

    def generate(self):
        print("Excel Report Generated")

    def export(self):
        print("Excel Report Exported")


pdf = PDFReport()
excel = ExcelReport()

pdf.generate()
pdf.export()

excel.generate()
excel.export()