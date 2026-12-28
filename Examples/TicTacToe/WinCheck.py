from abc import ABC, abstractmethod
from Board import Board
from Player import Player
class WinCheck(ABC):
    @abstractmethod
    def check_winner(self, board: Board, player: Player):
        pass

class WinCheckRow(WinCheck):
    def check_winner(self, board: Board, player: Player):
        for row in range(board.get_size()):
            for col in range(board.get_size()):
                if board.get_cell(row, col).get_symbol() != player.get_symbol():
                    return False
        return True

class WinCheckCol(WinCheck):
    def check_winner(self, board: Board, player: Player):
        for col in range(board.get_size()):
            for row in range(board.get_size()):
                if board.get_cell(row, col).get_symbol() != player.get_symbol():
                    return False
        return True

class WinCheckDiagonal(WinCheck):
    def check_winner(self, board: Board, player: Player):
        not_diagonal_match = False
        for i in range(board.get_size()):
            if board.get_cell(i, i).get_symbol() != player.get_symbol():
                not_diagonal_match = True
                break

        if not not_diagonal_match:
            return True
        not_diagonal_match = False
        for i in range(board.get_size()):
            if board.get_cell(i, board.get_size() - i - 1).get_symbol() != player.get_symbol():
                not_diagonal_match = True
                break
        return not not_diagonal_match
