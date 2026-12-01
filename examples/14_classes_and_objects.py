"""Lesson 14: Classes & objects (OOP basics)."""

from dataclasses import dataclass


class BankAccount:
    bank_name = "Python Bank"            # class attribute (shared)

    def __init__(self, owner, balance=0):
        self.owner = owner               # instance attributes
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            print("Deposit must be positive.")
            return
        self.balance += amount
        print(f"{self.owner}: deposited ₹{amount:,}. Balance ₹{self.balance:,}")

    def withdraw(self, amount):
        if amount > self.balance:
            print(f"{self.owner}: insufficient funds! Balance ₹{self.balance:,}")
            return
        self.balance -= amount
        print(f"{self.owner}: withdrew ₹{amount:,}. Balance ₹{self.balance:,}")

    def __str__(self):
        return f"{self.owner}'s account at {self.bank_name}: ₹{self.balance:,}"


acc1 = BankAccount("Priya", 5000)
acc2 = BankAccount("Rahul")
acc1.deposit(2000)
acc1.withdraw(10000)
acc1.withdraw(3000)
acc2.deposit(1500)
print(acc1)
print(acc2)


# inheritance
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def annual_salary(self):
        return self.salary * 12

    def describe(self):
        return f"{self.name} earns ₹{self.salary:,}/month"


class Manager(Employee):
    def __init__(self, name, salary, team_size):
        super().__init__(name, salary)
        self.team_size = team_size

    def describe(self):
        return f"{super().describe()} and manages {self.team_size} people"


for person in [Employee("Anil", 48000), Manager("Esha", 80000, 6)]:
    print(person.describe(), "| annual:", f"₹{person.annual_salary():,}")


# polymorphism
class Rectangle:
    def __init__(self, w, h):
        self.w, self.h = w, h

    def area(self):
        return self.w * self.h


class Circle:
    def __init__(self, r):
        self.r = r

    def area(self):
        return round(3.14159 * self.r ** 2, 2)


for shape in [Rectangle(4, 5), Circle(3), Rectangle(2, 2)]:
    print(type(shape).__name__, shape.area())


# dataclass
@dataclass
class Product:
    name: str
    price: float
    quantity: int = 0

    def total_value(self):
        return self.price * self.quantity


p = Product("Laptop", 55000, 3)
print(p, "| stock value:", p.total_value())
