from ChatMediator import ChatRoom
from User import User
if __name__ == '__main__':
    chat_room = ChatRoom()

    alice = User(chat_room, 'Alice')
    bob = User(chat_room, 'Bob')
    charlie = User(chat_room, 'Charlie')

    chat_room.register_user(alice)
    chat_room.register_user(bob)
    chat_room.register_user(charlie)

    alice.send('Hi from alice!')
    bob.send('Hi alice')
    charlie.send('Hi everyone')
