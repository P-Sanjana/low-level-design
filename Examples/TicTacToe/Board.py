from Cell import Cell
from enums import Symbol
from InvalidMoveException import InvalidMoveException
class Board:
    def __init__(self, size: int):
        self.size = size
        self.board = [[Cell() for j in range(size)] for i in range(size)]
        self.moves_count = 0

    def place_symbol(self, row: int, col: int, symbol: Symbol):
        if row < 0 or row >= self.size or col < 0 or col >= self.size:
            raise InvalidMoveException("Invalid position: Out of Bounds")
        if self.board[row][col].get_symbol() != Symbol.EMPTY:
            raise InvalidMoveException("Invalid position: Cell is already occupied")
        self.board[row][col].set_symbol(symbol)
        self.moves_count += 1
        return True

    def get_cell(self, row: int, col: int):
        if row < 0 or row >= self.size or col < 0 or col >= self.size:
            raise InvalidMoveException("Invalid position: Out of Bounds")
        return self.board[row][col]

    def is_full(self):
        return self.moves_count == self.size * self.size

    def print_board(self):
        print('--------------')
        for i in range(self.size):
            print('| ', end='')
            for j in range(self.size):
                print(f'{self.get_cell(i, j).get_symbol().value} | ', end='')
            print('\n--------------')

    def get_size(self):
        return self.size
