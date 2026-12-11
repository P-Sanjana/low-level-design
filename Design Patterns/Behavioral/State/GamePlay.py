from GameCharacter import GameCharacter
def playGame():
    character = GameCharacter()

    character.move(10, 20)
    character.jump()
    character.stop()
    character.jump()
    character.move(25, 35)
    character.stop()

if __name__ == '__main__':
    playGame()
