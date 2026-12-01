# Lesson 14: Classes & Objects (OOP Basics)

[⬅️ Previous: Error Handling](13-error-handling.md) | [🏠 Home](../README.md) | [📝 Exercises](../exercises/exercises.md)

---

## 🎯 What you will learn

- What **Object-Oriented Programming (OOP)** is
- Classes and objects (instances)
- The `__init__` method and `self`
- Attributes (data) and methods (behaviour)
- Class attributes vs instance attributes
- The `__str__` method for nice printing
- **Inheritance**: building new classes from existing ones
- **Encapsulation**: protecting data
- A quick look at `@dataclass`

---

## 1. What is OOP?

So far we stored data in variables, lists and dictionaries, and wrote separate functions to work on that data.
**Object-Oriented Programming** bundles **data** and the **functions that work on that data** together into **objects**.

**Real-world analogy:**

| Concept | Analogy | In code |
|---------|---------|---------|
| **Class** | The **blueprint** / design of a car | `class Car:` |
| **Object** (instance) | An actual car built from the blueprint | `my_car = Car("Red")` |
| **Attributes** | Properties: colour, brand, speed | `my_car.color` |
| **Methods** | Actions: start, brake, honk | `my_car.start()` |

One class → many objects, each with its own data.

> 💡 You have been using objects all along! `"hello".upper()`: `"hello"` is an object of class `str`, and `upper()` is one of its methods. `[1, 2].append(3)`: a `list` object and its `append` method.

---

## 2. Your first class

```python
class Dog:
    def __init__(self, name, age):
        self.name = name        # attribute
        self.age = age          # attribute

    def bark(self):             # method
        print(f"{self.name} says Woof! 🐶")

    def birthday(self):
        self.age += 1
        print(f"Happy birthday {self.name}! Now {self.age} years old.")


# Create objects (instances)
dog1 = Dog("Tommy", 3)
dog2 = Dog("Bruno", 5)

print(dog1.name)     # Tommy
print(dog2.age)      # 5
dog1.bark()          # Tommy says Woof! 🐶
dog2.birthday()      # Happy birthday Bruno! Now 6 years old.
```

### Understanding the parts

- **`class Dog:`** defines a new class. Class names use **CapitalizedWords** (PascalCase).
- **`__init__`** is a special method (the *constructor*). It runs **automatically** when you create an object, and sets up its starting data.
- **`self`** refers to **the object itself**. `self.name = name` means "store the name inside *this* dog".
  - Every method's first parameter is `self`.
  - You **don't** pass `self` when calling: `dog1.bark()`. Python passes it for you.
- **Attributes** are accessed with a dot: `dog1.name`.
- **Methods** are functions inside a class, called with a dot: `dog1.bark()`.

---

## 3. Example: a bank account

```python
class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            print("Deposit must be positive.")
            return
        self.balance += amount
        print(f"Deposited ₹{amount:,}. Balance: ₹{self.balance:,}")

    def withdraw(self, amount):
        if amount > self.balance:
            print(f"Insufficient funds! Balance: ₹{self.balance:,}")
            return
        self.balance -= amount
        print(f"Withdrew ₹{amount:,}. Balance: ₹{self.balance:,}")


acc1 = BankAccount("Priya", 5000)
acc2 = BankAccount("Rahul")          # balance defaults to 0

acc1.deposit(2000)
acc1.withdraw(10000)
acc1.withdraw(3000)
acc2.deposit(1500)
print(acc1.owner, acc1.balance)
print(acc2.owner, acc2.balance)
```

**Output:**
```
Deposited ₹2,000. Balance: ₹7,000
Insufficient funds! Balance: ₹7,000
Withdrew ₹3,000. Balance: ₹4,000
Deposited ₹1,500. Balance: ₹1,500
Priya 4000
Rahul 1500
```

Each account object keeps **its own** balance: changing `acc1` does not affect `acc2`.

---

## 4. Class attributes vs instance attributes

- **Instance attributes** (`self.x`) are different for every object.
- **Class attributes** are shared by **all** objects of the class.

```python
class Student:
    school = "Green Valley School"   # class attribute (shared)
    count = 0                        # class attribute (shared counter)

    def __init__(self, name, marks):
        self.name = name             # instance attributes
        self.marks = marks
        Student.count += 1

s1 = Student("Aarav", 78)
s2 = Student("Diya", 92)

print(s1.school, "|", s2.school)   # Green Valley School | Green Valley School
print(Student.count)               # 2
```

---

## 5. `__str__`: how an object prints

Without it, printing an object shows something unhelpful:

```python
print(s1)    # <__main__.Student object at 0x7f...>
```

Add a `__str__` method that returns a friendly string:

```python
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def __str__(self):
        return f"Student({self.name}, marks={self.marks})"

    def grade(self):
        if self.marks >= 70:
            return "A"
        elif self.marks >= 60:
            return "B"
        elif self.marks >= 50:
            return "C"
        return "D"

s = Student("Kabir", 66)
print(s)              # Student(Kabir, marks=66)
print(s.grade())      # B
```

Methods whose names start and end with double underscores (`__init__`, `__str__`, `__len__`, `__eq__`...) are called **special** or **"dunder"** methods. Python calls them automatically in certain situations.

---

## 6. Inheritance

**Inheritance** lets a new class (the **child**) reuse everything from an existing class (the **parent**) and add or change features.

```python
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def annual_salary(self):
        return self.salary * 12

    def describe(self):
        return f"{self.name} earns ₹{self.salary:,}/month"


class Manager(Employee):                       # Manager inherits from Employee
    def __init__(self, name, salary, team_size):
        super().__init__(name, salary)         # call the parent's __init__
        self.team_size = team_size             # new attribute

    def describe(self):                        # override (replace) a parent method
        return f"{super().describe()} and manages {self.team_size} people"


e = Employee("Anil", 48000)
m = Manager("Esha", 80000, 6)

print(e.describe())          # Anil earns ₹48,000/month
print(m.describe())          # Esha earns ₹80,000/month and manages 6 people
print(m.annual_salary())     # 960000  ← inherited from Employee
print(isinstance(m, Employee))   # True: a Manager IS an Employee
```

- `class Manager(Employee):` means Manager **is a kind of** Employee.
- `super()` gives access to the parent class's methods.
- **Overriding**: a child can define a method with the same name to change its behaviour.

### Polymorphism: same method name, different behaviour

```python
class Shape:
    def area(self):
        return 0

class Rectangle(Shape):
    def __init__(self, w, h):
        self.w, self.h = w, h
    def area(self):
        return self.w * self.h

class Circle(Shape):
    def __init__(self, r):
        self.r = r
    def area(self):
        return round(3.14159 * self.r ** 2, 2)

shapes = [Rectangle(4, 5), Circle(3), Rectangle(2, 2)]
for shape in shapes:
    print(type(shape).__name__, shape.area())
```

**Output:**
```
Rectangle 20
Circle 28.27
Rectangle 4
```

The loop calls `area()` without caring what kind of shape it is. Each object knows how to calculate its own area.

---

## 7. Encapsulation: protecting data

By convention, an attribute starting with an underscore (`_balance`) means "internal, don't touch directly from outside". Provide methods to change it safely.

A **property** lets you read a value like an attribute while controlling how it's accessed:

```python
class Account:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self._balance = balance        # "private" by convention

    @property
    def balance(self):                 # read-only access: acc.balance
        return self._balance

    def deposit(self, amount):
        if amount > 0:
            self._balance += amount

acc = Account("Neha", 1000)
acc.deposit(500)
print(acc.balance)     # 1500
acc.balance = 99999    # ❌ AttributeError: the balance can only change through deposit()
```

---

## 8. Bonus: `@dataclass` for simple data classes

For classes that mainly **store data**, the `dataclasses` module writes `__init__` and a nice printout for you:

```python
from dataclasses import dataclass

@dataclass
class Product:
    name: str
    price: float
    quantity: int = 0

    def total_value(self):
        return self.price * self.quantity

p = Product("Laptop", 55000, 3)
print(p)                  # Product(name='Laptop', price=55000, quantity=3)
print(p.total_value())    # 165000
```

---

## 9. Example: A mini library system

```python
class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.is_issued = False

    def __str__(self):
        status = "Issued" if self.is_issued else "Available"
        return f"'{self.title}' by {self.author} [{status}]"


class Library:
    def __init__(self, name):
        self.name = name
        self.books = []

    def add_book(self, book):
        self.books.append(book)

    def issue(self, title):
        for book in self.books:
            if book.title.lower() == title.lower():
                if book.is_issued:
                    print(f"Sorry, '{book.title}' is already issued.")
                else:
                    book.is_issued = True
                    print(f"You have borrowed '{book.title}'.")
                return
        print(f"'{title}' is not in the library.")

    def return_book(self, title):
        for book in self.books:
            if book.title.lower() == title.lower() and book.is_issued:
                book.is_issued = False
                print(f"Thank you for returning '{book.title}'.")
                return
        print(f"'{title}' was not issued from this library.")

    def show(self):
        print(f"\n📚 {self.name}")
        for book in self.books:
            print("  -", book)


lib = Library("City Library")
lib.add_book(Book("Wings of Fire", "A. P. J. Abdul Kalam"))
lib.add_book(Book("The Guide", "R. K. Narayan"))
lib.add_book(Book("Python Crash Course", "Eric Matthes"))

lib.issue("the guide")
lib.issue("The Guide")
lib.issue("Harry Potter")
lib.show()
lib.return_book("The Guide")
lib.show()
```

**Output:**
```
You have borrowed 'The Guide'.
Sorry, 'The Guide' is already issued.
'Harry Potter' is not in the library.

📚 City Library
  - 'Wings of Fire' by A. P. J. Abdul Kalam [Available]
  - 'The Guide' by R. K. Narayan [Issued]
  - 'Python Crash Course' by Eric Matthes [Available]
Thank you for returning 'The Guide'.

📚 City Library
  - 'Wings of Fire' by A. P. J. Abdul Kalam [Available]
  - 'The Guide' by R. K. Narayan [Available]
  - 'Python Crash Course' by Eric Matthes [Available]
```

Notice how objects work together: a `Library` object **contains** a list of `Book` objects.

---

## ⚠️ Common mistakes

| Mistake | Fix |
|---------|-----|
| Forgetting `self` in a method definition: `def bark():` | `def bark(self):` |
| Writing `name = name` instead of `self.name = name` in `__init__` | Use `self.` to store data on the object |
| Misspelling `__init__` (e.g. `_init_` or `__int__`) | Two underscores on **each** side: `__init__` |
| Calling a method without `()`: `dog.bark` | `dog.bark()` |
| Forgetting `super().__init__(...)` in a child class | Call it so the parent's attributes are set up |

---

## ✅ Summary

- A **class** is a blueprint; an **object** is an instance created from it.
- `__init__` sets up a new object; `self` refers to the current object.
- **Attributes** hold data (`obj.name`); **methods** are functions in the class (`obj.method()`).
- `__str__` controls how an object is printed.
- **Inheritance** (`class Child(Parent):`) reuses and extends code; use `super()` to call the parent.
- Use a leading underscore and methods/properties to protect internal data.

---

## 📝 Practice

1. Create a `Rectangle` class with `length` and `width`, and methods `area()` and `perimeter()`. *(4 × 5 → area 20, perimeter 18)*
2. Create a `Student` class with `name` and a list of `marks`, and methods `average()` and `result()` ("Pass" if every mark ≥ 35).
3. Add a `__str__` method to your `Student` class.
4. Create a `Car` class with `brand`, `model` and `speed = 0`, and methods `accelerate(amount)` and `brake(amount)` (speed can't go below 0).
5. Create a parent class `Animal` with a method `speak()`, and child classes `Dog`, `Cat` and `Cow` that override `speak()`. Loop through a list of animals and call `speak()` on each.
6. Extend the `BankAccount` class with a `transfer(other_account, amount)` method.

▶️ Run the example: [`examples/14_classes_and_objects.py`](../examples/14_classes_and_objects.py)

---

**🎓 Congratulations! You have completed the Python Basics course!**
Now test yourself with the [Practice Exercises](../exercises/exercises.md) and build the [Mini Projects](../projects/).

[⬅️ Previous: Error Handling](13-error-handling.md) | [🏠 Home](../README.md) | [📝 Exercises](../exercises/exercises.md)
