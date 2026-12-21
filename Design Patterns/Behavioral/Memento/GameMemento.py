class GameMemento:
    def __init__(self, level, health, position, inventory):
        self.state = {
            "level": level,
            "health": health,
            "position": position,
            "inventory": list(inventory)
        }

    def get_state(self):
        return self.state
