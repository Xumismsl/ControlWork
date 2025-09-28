class Animаl:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return "I am an animal"


class Dog(Animаl):
    def speak(self):
        return "Woof"


class Сat(Animаl):
    def speak(self):
        return "Meow"


dog = Dog("Buddy")
cat = Сat("Kitty")
print(dog.name, dog.speak())
print(cat.name, cat.speak())