from ScoreBoard import ScoreBoard
from Player import Player
from Game import Game
from InvalidMoveException import InvalidMoveException
class TicTacToeSystem:
    __instance = None

    def __init__(self):
        if TicTacToeSystem.__instance is not None:
            raise Exception('Use get_instance() method')
        self.game = None
        self.scoreboard = ScoreBoard()

    @staticmethod
    def get_instance():
        if TicTacToeSystem.__instance is None:
            TicTacToeSystem.__instance = TicTacToeSystem()
        return TicTacToeSystem.__instance

    def create_game(self, player1: Player, player2: Player, board_size: int):
        self.game = Game(player1, player2, board_size)
        self.game.add_observer(self.scoreboard)
        print(f'Game started between {player1.get_name()} (X) and {player2.get_name()} (O)')

    def make_move(self, player: Player, row: int, col: int):
        if self.game is None:
            print('No game in progress. Create a game to make moves')
            return
        try:
            self.game.make_move(player, row, col)
            self.print_board()
            print(f'Game status: {self.game.get_status().value}')
            if self.game.get_winner() is not None:
                print(f'Winner: {self.game.get_winner().get_name()}')
        except InvalidMoveException as e:
            print(f'Error: {e}')

    def print_board(self):
        return self.game.get_board().print_board()

    def print_scores(self):
        return self.scoreboard.print_scores()
