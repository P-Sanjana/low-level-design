from CharacterState import IdleState
class GameCharacter:
    def __init__(self):
        self.state = IdleState()
        self.position = (0, 0)

    def setState(self, newState):
        self.state = newState

    def setPosition(self, x, y):
        self.position = (x, y)

    def move(self, x, y):
        self.state.move(self, x, y)

    def jump(self):
        self.state.jump(self)

    def stop(self):
        self.state.stop(self)
