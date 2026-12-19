from abc import ABC
class AbstractUser(ABC):
    def __init__(self, mediator):
        self.mediator = mediator

    def notify_mediator(self, message):
        self.mediator.send_message(message, self)

class User(AbstractUser):
    def __init__(self, mediator, name):
        super().__init__(mediator)
        self.name = name

    def send(self, message):
        print(f'{self.name} sends message: {message}')
        self.notify_mediator(message)

    def receive(self, message, sender):
        print(f'{self.name} received from {sender}: {message}')

    def __str__(self):
        return self.name
