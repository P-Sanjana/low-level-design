from GameSubject import GameSubject
from Board import Board
from GameState import InProgressState, GameState
from enums import GameStatus
from WinCheck import WinCheckRow, WinCheckCol, WinCheckDiagonal
from Player import Player
class Game(GameSubject):
    def __init__(self, player1: Player, player2: Player, board_size: int):
        super().__init__()
        self.player1 = player1
        self.player2 = player2
        self.board = Board(board_size)
        self.winner = None
        self.state = InProgressState()
        self.status = GameStatus.IN_PROGRESS
        self.current_player = player1
        self.win_checks = [WinCheckCol(), WinCheckRow(), WinCheckDiagonal()]

    def make_move(self, player: Player, row: int, col: int):
        self.state.handle_move(self, player, row, col)

    def check_winner(self, player: Player) -> bool:
        for win_check in self.win_checks:
            if win_check.check_winner(self.board, player):
                return True
        return False

    def switch_player(self):
        self.current_player = self.player2 if self.current_player == self.player1 else self.player1

    def get_winner(self) -> Player:
        return self.winner

    def set_winner(self, player: Player):
        self.winner = player

    def set_state(self, state: GameState):
        self.state = state

    def set_status(self, status: GameStatus):
        self.status = status
        if status != GameStatus.IN_PROGRESS:
            self.notify_observers()

    def get_status(self) -> GameStatus:
        return self.status

    def get_board(self) -> Board:
        return self.board

    def get_current_player(self) -> Player:
        return self.current_player


