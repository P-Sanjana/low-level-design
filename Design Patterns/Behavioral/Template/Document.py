from InvoiceGenerator import InvoiceGenerator
from ReportGenerator import ReportGenerator
class Data:
    def getHeaders(self):
        return ['ID', 'Name', 'Value']

    def getRows(self):
        return [{"ID": 1,"Name": "Item A", "Value": 100.0},
            {"ID": 2, "Name": "Item B", "Value": 150.5},
            {"ID": 3, "Name": "Item C", "Value": 75.25}]
if __name__ == '__main__':
    invoiceGenerator = InvoiceGenerator()
    invoiceGenerator.generate('/invoice.pdf', Data())

    reportGenerator = ReportGenerator()
    reportGenerator.generate('/report.pdf', Data())
