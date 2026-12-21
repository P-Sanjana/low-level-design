class StateManager:
    def __init__(self):
        self.states = []

    def save_game(self, memento):
        self.states.append(memento.save())

    def restore_last_save(self):
        if self.states:
            return self.states.pop()
        raise Exception('No saved games!')
