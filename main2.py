class Dog :
    species = "Dog"
    def __init__(self, breed, colour):
        self.breed = breed
        self.colour = colour
blu = Dog("German Sheperd", "Goldish black")
woo = Dog("Golden Retriver", "Gold")
print("Blu is a {}".format(blu.species))
print("Woo is also a {}".format(woo.species))
print("{} is {}  in colour".format(blu.breed, blu.colour))
print("{} is {}  in colour".format(woo.breed, woo.colour))