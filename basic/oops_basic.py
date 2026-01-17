# Simple class and object example

class Student():
    def __init__(self, name):
        self.name = name   # store student name

s1 = Student("Simar")     # create object
print(s1.name)


# Class with method example

class Car():
    def __init__(self, brand, year):
        self.brand = brand
        self.year = year

    def details(self):
        print(self.brand, self.year)   # display car details

c1 = Car("Audi", 2017)
c1.details()


# Static method example

class Collage():
    @staticmethod
    def welcome():
        print("welcome to the campus")

Collage.welcome()


# Dog class example with methods

class Dog():
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def bark(self):
        print(self.name, "says woof!")

    def Age(self):
        print(self.name, "is", self.age, "years old")

dog1 = Dog("Rommy", 5)
dog1.bark()
dog1.Age()


# Bank account example

class Account():
    def __init__(self, bal, acc):
        self.balance = bal
        self.account_no = acc

    def get_balance(self):
        return self.balance   # return current balance

    def credit(self, amount):
        self.balance += amount
        print(amount, "is been credited")
        print("Balance:", self.get_balance())

    def debit(self, amount):
        self.balance -= amount
        print(amount, "is been debited")
        print("Balance:", self.get_balance())

s1 = Account(50000, 2345)
s1.credit(1000)
s1.debit(500)
s1.credit(15465)
