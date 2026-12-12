from DocumentGenerator import DocumentGenerator
class ReportGenerator(DocumentGenerator):
    def addHeader(self, data):
        print(f"Adding headers: {', '.join(data.getHeaders())} to Report")

    def addBody(self, data):
        print('Adding body to Report:')
        for d in data.getRows():
            print(d)
