# Simple inheritance example

class Account:
    def show(self):
        print("This is an account")

class SavingsAccount(Account):
    def display(self):
        print("This is a savings account")

s1 = SavingsAccount()   # object of child class
s1.show()               # calling parent class method
s1.display()            # calling child class method


# Inheritance with constructor example

class Car():
    def __init__(self, name, type, price):
        self.name = name
        self.type = type
        self.price = price

    def EV(self):
        print(self.name, "is an EV vehicle")

class BMW(Car):
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def Price(self):
        print("This car cost", self.price)

car1 = BMW("M5", 15000000)
car1.EV()               # method inherited from Car
car1.Price()            # BMW class method


# Static method with inheritance example

class Animal():
    @staticmethod
    def animal():
        print("Every animal is amazing")

class Dog(Animal):
    def __init__(self, name, nature):
        self.name = name
        self.nature = nature

    def behaviour(self):
        print(self.name, "is", self.nature)

d1 = Dog("Rommy", "friendly")
Animal.animal()         # calling static method from parent class
d1.behaviour()          # calling child class method
