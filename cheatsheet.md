# 📄 Python Basics Cheat Sheet

[🏠 Home](README.md)

A one-page reminder of everything in this course.

---

## Basics

```python
print("Hello", name, sep=" ", end="\n")   # output
name = input("Name: ")                      # input (always a str!)
age = int(input("Age: "))                   # convert to int
# comment
x, y = 1, 2          # multiple assignment
x, y = y, x          # swap
```

## Data types

| Type | Example | Convert |
|------|---------|---------|
| `int` | `42` | `int("42")` |
| `float` | `3.14` | `float("3.14")` |
| `str` | `"hi"` | `str(42)` |
| `bool` | `True`, `False` | `bool(0)` → False |
| `None` | `None` | |
| `list` | `[1, 2, 3]` | `list("abc")` |
| `tuple` | `(1, 2)` | `tuple([1, 2])` |
| `dict` | `{"a": 1}` | `dict(zip(keys, values))` |
| `set` | `{1, 2}` | `set([1, 1, 2])` |

`type(x)` shows the type.

## Operators

```python
+  -  *  /     # / always gives a float
//  %  **      # floor division, remainder, power
==  !=  >  <  >=  <=
and  or  not
in  not in     # membership
is  is not     # identity (use for None)
x += 1         # x = x + 1
```

## Strings

```python
s = "Hello, World"
s[0], s[-1], s[0:5], s[::-1]     # 'H', 'd', 'Hello', reversed
len(s)
s.upper()  s.lower()  s.title()  s.strip()
s.replace("World", "Python")
s.split(", ")          # ['Hello', 'World']
"-".join(["a", "b"])   # 'a-b'
s.find("o")  s.count("l")  s.startswith("He")
s.isdigit()  s.isalpha()
f"{name} is {age}"     # f-string
f"{3.14159:.2f}"  f"{1500000:,}"  f"{0.25:.0%}"  f"{'x':>5}"
```

## Conditions

```python
if x > 0:
    ...
elif x == 0:
    ...
else:
    ...

label = "Adult" if age >= 18 else "Minor"

match command:            # Python 3.10+
    case "start": ...
    case _: ...
```

Falsy values: `0`, `0.0`, `""`, `[]`, `{}`, `set()`, `None`, `False`.

## Loops

```python
for i in range(5):            # 0..4
for i in range(1, 11, 2):     # 1, 3, 5, 7, 9
for item in my_list:
for i, item in enumerate(my_list, start=1):
for a, b in zip(list1, list2):
for key, value in my_dict.items():

while condition:
    ...
break      # exit the loop
continue   # next round
```

## Lists

```python
nums = [5, 2, 9]
nums.append(4)  nums.insert(0, 1)  nums.extend([7, 8])
nums.remove(9)  nums.pop()  nums.pop(0)  del nums[0]
nums.sort()  nums.sort(reverse=True)  sorted(nums)
len(nums)  sum(nums)  max(nums)  min(nums)
nums.index(2)  nums.count(2)  2 in nums
copy = nums.copy()
squares = [n ** 2 for n in range(10) if n % 2 == 0]
```

## Dictionaries

```python
d = {"name": "Asha", "age": 28}
d["name"]                 # KeyError if missing
d.get("city", "N/A")      # safe
d["city"] = "Pune"        # add / update
d.update({"age": 29})
del d["age"];  d.pop("city")
d.keys()  d.values()  d.items()
counts[x] = counts.get(x, 0) + 1     # counting pattern
{k: v for k, v in d.items() if v}    # comprehension
```

## Sets

```python
a, b = {1, 2, 3}, {3, 4}
a | b   a & b   a - b   a ^ b        # union, intersection, difference, symmetric
a.add(5)  a.discard(1)
```

## Functions

```python
def greet(name, greeting="Hello"):
    """Docstring: what the function does."""
    return f"{greeting}, {name}!"

greet("Ravi")                      # positional
greet(greeting="Hi", name="Ravi")  # keyword

def total(*args): return sum(args)
def show(**kwargs): print(kwargs)

square = lambda x: x ** 2
sorted(people, key=lambda p: p["age"])
```

## Modules

```python
import math                  # math.sqrt(16)
import random                # random.randint(1, 6), random.choice(lst)
from datetime import date, datetime, timedelta
import json, csv, os
from pathlib import Path

if __name__ == "__main__":
    main()
```

```bash
pip install requests
python -m venv .venv
```

## Files

```python
with open("file.txt", "w", encoding="utf-8") as f:   # "r" read, "w" write, "a" append
    f.write("text\n")

with open("file.txt", encoding="utf-8") as f:
    for line in f:
        print(line.strip())

import csv
with open("data.csv", newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        print(row["name"])

import json
with open("data.json", "w", encoding="utf-8") as f:
    json.dump(data, f, indent=2)
with open("data.json", encoding="utf-8") as f:
    data = json.load(f)
```

## Errors

```python
try:
    x = int(text)
except ValueError as e:
    print("Not a number:", e)
except (KeyError, IndexError):
    ...
else:
    print("No error")
finally:
    print("Always runs")

raise ValueError("Invalid input")
```

Common: `ValueError`, `TypeError`, `NameError`, `IndexError`, `KeyError`, `ZeroDivisionError`, `FileNotFoundError`.

## Classes

```python
class Account:
    bank = "Python Bank"                  # class attribute

    def __init__(self, owner, balance=0):
        self.owner = owner                # instance attributes
        self.balance = balance

    def deposit(self, amount):            # method
        self.balance += amount

    def __str__(self):
        return f"{self.owner}: ₹{self.balance}"


class SavingsAccount(Account):            # inheritance
    def __init__(self, owner, balance=0, rate=0.04):
        super().__init__(owner, balance)
        self.rate = rate

acc = SavingsAccount("Neha", 1000)
acc.deposit(500)
print(acc)            # Neha: ₹1500
```

---

[🏠 Home](README.md)
