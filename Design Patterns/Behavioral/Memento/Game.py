from GameMemento import GameMemento
class Game:
    def __init__(self):
        self.level = 1
        self.health = 100
        self.position = (0, 0)
        self.inventory = []

    def play(self):
        self.level += 1
        self.health -= 20
        self.position = (self.position[0] + 5, self.position[1] + 8)
        self.inventory.append('sword')
        print(f'Playing level: {self.level} with health: {self.health} and inventory: {self.inventory} at position {self.position}')

    def save(self):
        print('Saving the game state')
        return GameMemento(self.level, self.health, self.position, self.inventory)

    def restore(self, memento):
        print('Restoring the game state')
        state = memento.get_state()
        self.level = state['level']
        self.health = state['health']
        self.position = state['position']
        self.inventory = list(state['inventory'])

    def show_state(self):
        print(f'Game state: level: {self.level}, health: {self.health}, position: {self.position}, inventory: {self.inventory}')



