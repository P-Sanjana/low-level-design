from abc import ABC, abstractmethod
from Player import Player
from InvalidMoveException import InvalidMoveException
from enums import GameStatus
class GameState(ABC):
    @abstractmethod
    def handle_move(self, game, player: Player, row: int, col: int):
        pass

class InProgressState(GameState):
    def handle_move(self, game, player: Player, row: int, col: int):
        if game.get_current_player() != player:
            raise InvalidMoveException('Not your turn')

        game.get_board().place_symbol(row, col, player.get_symbol())

        if game.check_winner(player):
            game.set_winner(player)
            game.set_state(WinnerState())
            game.set_status(GameStatus.WINNER_O if player.get_symbol() == 'O' else GameStatus.WINNER_X)
        elif game.get_board().is_full():
            game.set_state(DrawState())
            game.set_status(GameStatus.DRAW)
        else:
            game.switch_player()

class WinnerState(GameState):
    def handle_move(self, game, player: Player, row: int, col: int):
        raise InvalidMoveException('Game is already finished. It is a draw')

class DrawState(GameState):
    def handle_move(self, game, player: Player, row: int, col: int):
        raise InvalidMoveException(f'Game is already finished. {game.get_winner().get_name()} won')
