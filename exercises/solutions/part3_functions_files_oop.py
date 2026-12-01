"""Solutions: Part 3, Functions, Files, Errors & OOP (exercises 21–30).

Run:  python exercises/solutions/part3_functions_files_oop.py
Files are created in a temporary folder and cleaned up automatically.
"""

import csv
import json
import tempfile
from pathlib import Path

WORK = Path(tempfile.mkdtemp())   # a scratch folder for the file exercises


# ---------------------------------------------------------------- 21
def is_prime(n):
    """Return True if n is a prime number."""
    if n < 2:
        return False
    for d in range(2, int(n ** 0.5) + 1):
        if n % d == 0:
            return False
    return True


print("=== Exercise 21: Prime checker ===")
primes = [n for n in range(1, 101) if is_prime(n)]
print(f"{len(primes)} primes")


# ---------------------------------------------------------------- 22
def factorial_loop(n):
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


def factorial_recursive(n):
    return 1 if n <= 1 else n * factorial_recursive(n - 1)


print("\n=== Exercise 22: Factorial two ways ===")
print(factorial_loop(7), factorial_recursive(7))


# ---------------------------------------------------------------- 23
def fibonacci(n):
    """Return a list of the first n Fibonacci numbers."""
    sequence = []
    a, b = 0, 1
    for _ in range(n):
        sequence.append(a)
        a, b = b, a + b
    return sequence


print("\n=== Exercise 23: Fibonacci list ===")
print(fibonacci(10))


# ---------------------------------------------------------------- 24
def password_strength(pw):
    rules = [
        any(c.isupper() for c in pw),
        any(c.islower() for c in pw),
        any(c.isdigit() for c in pw),
        any(not c.isalnum() for c in pw),
    ]
    passed = sum(rules)          # True counts as 1, False as 0
    if len(pw) >= 8 and passed == 4:
        return "Strong"
    if len(pw) >= 8 and passed >= 2:
        return "Medium"
    return "Weak"


print("\n=== Exercise 24: Password strength ===")
for pw in ["abc", "password123", "Pa$$w0rd2026"]:
    print(f"{pw!r} -> {password_strength(pw)}")


# ---------------------------------------------------------------- 25
def to_number(text, default=0):
    try:
        return float(text)
    except (ValueError, TypeError):
        return default


print("\n=== Exercise 25: Safe conversion ===")
print(to_number("12.5"), to_number("abc"), to_number("", None))


# ---------------------------------------------------------------- 26
print("\n=== Exercise 26: Stock value from a CSV ===")
products_file = WORK / "products.csv"
products = [("Laptop", 55000, 3), ("Mouse", 600, 25), ("Monitor", 12000, 4)]
with open(products_file, "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["name", "price", "quantity"])
    writer.writerows(products)

total_value = 0
with open(products_file, newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        total_value += float(row["price"]) * int(row["quantity"])
print(f"Total stock value: ₹{total_value:,.0f}")


# ---------------------------------------------------------------- 27
def file_stats(path):
    """Return (lines, words, characters) for a text file, or None if missing."""
    try:
        with open(path, encoding="utf-8") as f:
            text = f.read()
    except FileNotFoundError:
        print(f"Sorry, '{path}' does not exist.")
        return None
    return len(text.splitlines()), len(text.split()), len(text)


print("\n=== Exercise 27: File statistics ===")
sample = WORK / "sample.txt"
sample.write_text("Python is fun.\nFiles are easy.\nPractice every day!\n", encoding="utf-8")
print("lines, words, characters =", file_stats(sample))
print(file_stats(WORK / "missing.txt"))


# ---------------------------------------------------------------- 28
class ShoppingCart:
    def __init__(self):
        self.items = {}          # name -> (price, quantity)

    def add_item(self, name, price, qty=1):
        if name in self.items:
            old_price, old_qty = self.items[name]
            self.items[name] = (price, old_qty + qty)
        else:
            self.items[name] = (price, qty)

    def remove_item(self, name):
        self.items.pop(name, None)

    def subtotal(self):
        return sum(price * qty for price, qty in self.items.values())

    def total(self, gst_rate=0.18):
        return self.subtotal() * (1 + gst_rate)


print("\n=== Exercise 28: Shopping cart class ===")
cart = ShoppingCart()
cart.add_item("Notebook", 60, 5)
cart.add_item("Pen", 15, 10)
cart.add_item("Bag", 850)
cart.remove_item("Pen")
print(f"Subtotal: ₹{cart.subtotal():,.2f}")
print(f"Total with 18% GST: ₹{cart.total():,.2f}")


# ---------------------------------------------------------------- 29
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def average(self):
        return round(sum(self.marks) / len(self.marks), 1)

    def grade(self):
        avg = self.average()
        if avg >= 70:
            return "A"
        if avg >= 60:
            return "B"
        if avg >= 50:
            return "C"
        return "D"


class Classroom:
    def __init__(self):
        self.students = []

    def add(self, student):
        self.students.append(student)

    def topper(self):
        return max(self.students, key=lambda s: s.average())

    def class_average(self):
        return round(sum(s.average() for s in self.students) / len(self.students), 1)


print("\n=== Exercise 29: Student and Classroom classes ===")
room = Classroom()
room.add(Student("Aarav", [40, 35, 79, 71, 41]))
room.add(Student("Meera", [49, 80, 90, 89, 55]))
room.add(Student("Sara", [77, 61, 86, 64, 82]))
for s in room.students:
    print(f"  {s.name}: average {s.average()}, grade {s.grade()}")
best = room.topper()
print(f"Topper: {best.name} ({best.average()})")
print(f"Class average: {room.class_average()}")


# ---------------------------------------------------------------- 30
def load_inventory(path):
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return {}


def save_inventory(path, inventory):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(inventory, f, indent=2)


def update_stock(inventory, item, change):
    new_qty = inventory.get(item, 0) + change
    if new_qty < 0:
        raise ValueError(f"Not enough {item}: only {inventory.get(item, 0)} left")
    inventory[item] = new_qty


print("\n=== Exercise 30: Inventory saved to JSON ===")
inv_file = WORK / "inventory.json"
inventory = load_inventory(inv_file)       # file doesn't exist yet → {}
update_stock(inventory, "apple", 50)
update_stock(inventory, "mango", 20)
update_stock(inventory, "apple", -15)      # sell 15 apples
save_inventory(inv_file, inventory)
print(load_inventory(inv_file))
try:
    update_stock(inventory, "mango", -100)
except ValueError as e:
    print("Error:", e)

# clean up the scratch folder
for p in WORK.iterdir():
    p.unlink()
WORK.rmdir()
