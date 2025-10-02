class Mammal1:
    __Kingdom = "animals"
    def __init__(self, name, type, sound):
        self.name = name
        self.type = type
        self.sound = sound
    def make_sound(self):
        return f"{self.name} makes {self.sound}"
    def get_kingdom(self):
        return self.__Kingdom
    def info(self):
        return f"{self.name} is of type {self.type}"
mammal1 = Mammal1("Dog", "Domestic", "Bark")
print(mammal1.make_sound())
print(mammal1.get_kingdom())
print(mammal1.info())