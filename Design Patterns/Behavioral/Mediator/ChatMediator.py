from abc import ABC, abstractmethod
class ChatMediator(ABC):
    @abstractmethod
    def send_message(self, message, sender):
        pass

class ChatRoom(ChatMediator):
    def __init__(self):
        self.users = []

    def register_user(self, user):
        self.users.append(user)

    def send_message(self, message, sender):
        for user in self.users:
            if user != sender:
                user.receive(message, sender)
                