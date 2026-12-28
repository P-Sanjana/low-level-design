from enums import Symbol
class Player:
    def __init__(self, name: str, symbol: Symbol):
        self.symbol = symbol
        self.name = name

    def get_name(self):
        return self.name

    def get_symbol(self):
        return self.symbol
