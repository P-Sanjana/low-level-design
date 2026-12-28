from GameObserver import GameObserver
from Game import Game
class ScoreBoard(GameObserver):
    def __init__(self):
        self.scores = {}

    def update(self, game: Game):
        if game.get_winner() is not None:
            winner = game.get_winner().get_name()
            self.scores[winner] = self.scores.get(winner, 0) + 1
            print(f'{winner} wins!, Their new score is {self.scores[winner]}')

    def print_scores(self):
        print('\n --- Overall Scoreboard ---')
        if not self.scores:
            print('No games won')
            return
        for winner, score in self.scores.items():
            print(f'Player: {winner:<10} | Wins: {score}')
        print('----------------------')
        