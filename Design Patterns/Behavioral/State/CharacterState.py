from abc import ABC, abstractmethod
class StateInterface(ABC):
    @abstractmethod
    def move(self, character, x, y):
        pass

    @abstractmethod
    def jump(self, character):
        pass

    @abstractmethod
    def stop(self, character):
        pass

class IdleState(StateInterface):
    def move(self, character, x, y):
        print(f'Moved the character to x: {x} and y; {y} position')
        character.setPosition(x, y)
        character.setState(RunningState())

    def jump(self, character):
        print('Character is jumping')
        character.setState(RunningState())

    def stop(self, character):
        print('Already idle')

class RunningState(StateInterface):
    def move(self, character, x, y):
        print('Cannot move while running')

    def jump(self, character):
        print('Character is jumping')
        character.setState(JumpState())

    def stop(self, character):
        print('Character stopped jumping and is in idle state')
        character.setState(IdleState())

class JumpState(StateInterface):
    def move(self, character, x, y):
        print('Cannot move while jumping')

    def jump(self, character):
        print('Already jumping')

    def stop(self, character):
        print('Character stopped jumping and is in idle state')
        character.setState(IdleState())
