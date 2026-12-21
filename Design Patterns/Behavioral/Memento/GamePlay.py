from Game import Game
from StateManager import StateManager
if __name__ == '__main__':
    game = Game()
    state_manager = StateManager()

    game.show_state()

    game.play()
    state_manager.save_game(game)

    game.play()
    state_manager.save_game(game)

    game.restore(state_manager.restore_last_save())
    game.show_state()

    game.restore(state_manager.restore_last_save())
    game.show_state()

