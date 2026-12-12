from DocumentGenerator import DocumentGenerator
class InvoiceGenerator(DocumentGenerator):
    def addHeader(self, data):
        print(f"Adding headers: {', '.join(data.getHeaders())} to Invoice")

    def addBody(self, data):
        print("Adding body to Invoice:")
        for d in data.getRows():
            print(d)


