from TicTacToeSystem import TicTacToeSystem
from Player import Player
from enums import Symbol
class TicTacToeDemo:
    @staticmethod
    def main():
        system = TicTacToeSystem.get_instance()

        alice = Player('Alice', Symbol.X)
        bob = Player('Bob', Symbol.O)

        system.create_game(alice, bob, 3)
        system.print_board()

        system.make_move(alice, 1, 1)
        system.make_move(bob, 0, 0)
        system.make_move(alice, 0, 2)
        system.make_move(bob, 1, 0)
        system.make_move(alice, 2, 0)
        system.print_board()

        system.create_game(alice, bob, 3)
        system.print_board()

        system.make_move(alice, 0, 0)
        system.make_move(bob, 0, 1)
        system.make_move(alice, 0, 2)
        system.make_move(bob, 1, 1)
        system.make_move(alice, 1, 0)
        system.make_move(bob, 1, 2)
        system.make_move(alice, 2, 1)
        system.make_move(bob, 2, 0)
        system.make_move(alice, 2, 2)
        system.print_board()

        print('-------------------------------')

        system.print_scores()

if __name__ == '__main__':
    TicTacToeDemo.main()
