class Person:
    def __init__(self, age):
        self.__age = age

    def get_age(self):
        return self.__age

    def set_age(self, age):
        if age > 0:
            self.__age = age
        else:
            print("Возраст не может быть отрицательным")

Pers = Person(20)
print(Pers.get_age())