from abc import ABC, abstractmethod
class DocumentGenerator(ABC):
    def generate(self, filepath, data):
        self.openFile(filepath)
        self.addHeader(data)
        self.addBody(data)
        self.addFooter()
        self.export(filepath)

    def openFile(self, filepath):
        print(f'Opening file at {filepath}')
    @abstractmethod
    def addHeader(self, data):
        pass

    @abstractmethod
    def addBody(self, data):
        pass

    def addFooter(self):
        print('Adding generic footer')

    def export(self, filepath):
        print(f'Exported file at {filepath}')
