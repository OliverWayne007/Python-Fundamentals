print()

# Youtube Video Link : https://www.youtube.com/watch?v=6c6NYPjO_rI&list=PLqXS1b2lRpYRCbHe3sG5viisehpADOWUv&index=2

class Guitar:
    def __init__(self):
        print(self , '\n')
        self.num_of_strings = 6
        self.play()
        self.description = "It is a Musical Instrument"

    def play(self):
        print("Guitar playing: " , "pam pam pam pam" , '\n')


class ElectricGuitar(Guitar):
    def __init__(self):
        print(self , '\n')
        super().__init__()
        self.num_of_strings = 8
        self.color = "Black"

    def play(self):
        print("Electric Guitar playing: " , "pam---pam---pam" , '\n')

    def playLouder(self):
        print("Electric Guitar playing louder: " , "pam pam pam pam".upper() , '\n')


guitar = Guitar();

print("Number of strings in Guitar: " , guitar.num_of_strings , '\n')

print()

electricGuitar = ElectricGuitar()

electricGuitar.playLouder()

print("Number of strings in Electric Guitar: " , electricGuitar.num_of_strings , '\n')

electricGuitar.play()

print("The color of the electric guitar is: " , electricGuitar.color , '\n')

print("The description of the electric guitar is: " , electricGuitar.description , '\n')