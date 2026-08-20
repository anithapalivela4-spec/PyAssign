class ReportGenerator:
    def generate(self, name):
        print("Report generated for:", name)


class Employee:
    def create_report(self):
        report = ReportGenerator()
        report.generate("Ravi")


e = Employee()
e.create_report()