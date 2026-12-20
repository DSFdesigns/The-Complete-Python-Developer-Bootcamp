# @classmethod and @staticmethod

class PlayerCharacter:# Singular
    membership = True
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def shout(self):
        print(f'My name is {self.name}')

    @classmethod
    def adding_things(cls, num1, num2): # class method
        return cls('Teddy', num1 + num2)

    @staticmethod # no access to cls
    def adding_things2(num1, num2):
        return num1 + num2

#player1 = PlayerCharacter('Darby', 44)
#player2 = PlayerCharacter('Tom', 21)
player3 = PlayerCharacter.adding_things(2, 3)

#print(player1.shout())
#print(player1.adding_things(2, 3))
#print(PlayerCharacter.adding_things(2, 3))
print(player3.age)
print(player3.name)