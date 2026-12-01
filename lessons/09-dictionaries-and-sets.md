# Lesson 09: Dictionaries & Sets

[⬅️ Previous: Lists & Tuples](08-lists-and-tuples.md) | [🏠 Home](../README.md) | [Next: Functions ➡️](10-functions.md)

---

## 🎯 What you will learn

- **Dictionaries**: storing data as `key: value` pairs
- Reading, adding, updating and deleting items
- Safe access with `get()`
- Looping through dictionaries with `keys()`, `values()`, `items()`
- Nested dictionaries and lists of dictionaries (like rows of a table)
- Counting with dictionaries, and dictionary comprehensions
- **Sets**: unique values and set operations (union, intersection, difference)

---

## 1. What is a dictionary?

A **dictionary** stores data as **key → value** pairs, like a real dictionary (word → meaning) or a phone book (name → number).

```python
student = {
    "name": "Diya Singh",
    "roll_no": 102,
    "class": "10-B",
    "marks": 68.8,
}
```

- Use curly braces `{ }`.
- Each item is `key: value`, separated by commas.
- **Keys must be unique** and unchangeable (usually strings or numbers).
- Values can be **anything**: numbers, strings, lists, even other dictionaries.

**Why use a dictionary instead of a list?** With a list you must remember positions (`student[2]` is the class?). With a dictionary you use meaningful names: `student["class"]`.

---

## 2. Accessing values

```python
print(student["name"])       # Diya Singh
print(student["marks"])      # 68.8
print(student["age"])        # ❌ KeyError: 'age'
```

### Safe access with `get()`

```python
print(student.get("age"))              # None (no error)
print(student.get("age", "Unknown"))   # Unknown (a default value)
print(student.get("name", "Unknown"))  # Diya Singh
```

### Check if a key exists

```python
print("name" in student)     # True
print("age" in student)      # False
```

---

## 3. Adding, updating and deleting

```python
student = {"name": "Diya Singh", "class": "10-B"}

student["age"] = 15                  # add a new key
student["class"] = "11-A"            # update an existing key
student.update({"city": "Delhi", "age": 16})   # add/update several at once
print(student)
# {'name': 'Diya Singh', 'class': '11-A', 'age': 16, 'city': 'Delhi'}

del student["city"]                  # delete a key
age = student.pop("age")             # remove and return the value
print(age)                           # 16
print(student)                       # {'name': 'Diya Singh', 'class': '11-A'}
print(len(student))                  # 2
```

---

## 4. Looping through a dictionary

```python
prices = {"apple": 120, "mango": 80, "banana": 40}

# Keys (default)
for fruit in prices:
    print(fruit)

# Values
for price in prices.values():
    print(price)

# Keys and values together (most common!)
for fruit, price in prices.items():
    print(f"{fruit:<8} ₹{price}/kg")
```

**Output of the last loop:**
```
apple    ₹120/kg
mango    ₹80/kg
banana   ₹40/kg
```

**Useful operations:**

```python
print(list(prices.keys()))      # ['apple', 'mango', 'banana']
print(sum(prices.values()))     # 240
print(max(prices, key=prices.get))   # apple (key with the highest value)

# Sort by value (price), highest first
for fruit, price in sorted(prices.items(), key=lambda item: item[1], reverse=True):
    print(fruit, price)
```
*(`lambda` is a tiny one-line function; see Lesson 10.)*

---

## 5. Lists of dictionaries: like a table

This is how real data (from CSV files, databases, APIs and JSON) usually looks in Python.

```python
employees = [
    {"id": "E101", "name": "Anil Mehra",   "dept": "Sales", "salary": 48000},
    {"id": "E103", "name": "Chetan Bhave", "dept": "IT",    "salary": 71000},
    {"id": "E105", "name": "Esha Goel",    "dept": "IT",    "salary": 80000},
    {"id": "E107", "name": "Gauri Kulkarni", "dept": "Marketing", "salary": 37000},
]

# Print all IT employees
for emp in employees:
    if emp["dept"] == "IT":
        print(emp["name"], emp["salary"])

# Total salary
total = sum(emp["salary"] for emp in employees)
print("Total salary:", total)        # Total salary: 236000

# Highest-paid employee
top = max(employees, key=lambda e: e["salary"])
print("Top earner:", top["name"])    # Top earner: Esha Goel
```

---

## 6. Nested dictionaries

```python
school = {
    "Aarav": {"maths": 40, "science": 35, "english": 79},
    "Diya":  {"maths": 59, "science": 52, "english": 52},
}

print(school["Diya"]["maths"])      # 59

for name, subjects in school.items():
    total = sum(subjects.values())
    print(f"{name}: total = {total}")
```

**Output:**
```
59
Aarav: total = 154
Diya: total = 163
```

---

## 7. Counting with a dictionary

A classic task: count how many times each item appears.

```python
text = "the cat and the dog and the bird"
counts = {}
for word in text.split():
    counts[word] = counts.get(word, 0) + 1
print(counts)
# {'the': 3, 'cat': 1, 'and': 2, 'dog': 1, 'bird': 1}
```

`counts.get(word, 0)` returns the current count, or `0` the first time we see the word.

> 💡 The standard library has a ready-made tool for this: `from collections import Counter` → `Counter(text.split())`.

**Group items:**

```python
sales = [("North", 15000), ("South", 7500), ("North", 33000), ("East", 4000), ("South", 12000)]
by_region = {}
for region, amount in sales:
    by_region[region] = by_region.get(region, 0) + amount
print(by_region)    # {'North': 48000, 'South': 19500, 'East': 4000}
```

---

## 8. Dictionary comprehensions

```python
{key_expr: value_expr for item in sequence}
```

```python
squares = {n: n ** 2 for n in range(1, 6)}
print(squares)     # {1: 1, 2: 4, 3: 9, 4: 16, 5: 25}

prices = {"apple": 120, "mango": 80, "banana": 40}
discounted = {fruit: price * 0.9 for fruit, price in prices.items()}
print(discounted)  # {'apple': 108.0, 'mango': 72.0, 'banana': 36.0}

cheap = {f: p for f, p in prices.items() if p < 100}
print(cheap)       # {'mango': 80, 'banana': 40}

names = ["Aarav", "Diya", "Kabir"]
marks = [78, 92, 85]
report = dict(zip(names, marks))
print(report)      # {'Aarav': 78, 'Diya': 92, 'Kabir': 85}
```

---

## 9. Sets: unique values only

A **set** is an **unordered** collection with **no duplicates**. Use curly braces (without `key:`) or `set()`.

```python
colors = {"red", "green", "blue", "red"}
print(colors)          # {'red', 'green', 'blue'}  (duplicate removed; order may vary)

numbers = [1, 2, 2, 3, 3, 3, 4]
unique = set(numbers)
print(unique)          # {1, 2, 3, 4}
print(len(unique))     # 4

empty = set()          # ⚠️ {} creates an empty DICTIONARY, not a set
```

**Set methods:**

```python
s = {1, 2, 3}
s.add(4)          # {1, 2, 3, 4}
s.remove(2)       # {1, 3, 4}  (error if missing)
s.discard(10)     # no error if missing
print(3 in s)     # True (very fast membership check)
```

> Sets have **no index**: `s[0]` gives an error, because sets have no order.

### Set operations

```python
python_students = {"Aarav", "Diya", "Kabir", "Isha"}
excel_students  = {"Diya", "Isha", "Rohan", "Meera"}
```

| Operation | Symbol | Method | Result |
|-----------|--------|--------|--------|
| **Union**: in either | `a \| b` | `a.union(b)` | {Aarav, Diya, Kabir, Isha, Rohan, Meera} |
| **Intersection**: in both | `a & b` | `a.intersection(b)` | {Diya, Isha} |
| **Difference**: in a but not b | `a - b` | `a.difference(b)` | {Aarav, Kabir} |
| **Symmetric difference**: in one only | `a ^ b` | `a.symmetric_difference(b)` | {Aarav, Kabir, Rohan, Meera} |

```python
print(python_students & excel_students)     # {'Diya', 'Isha'}  (order may vary)
print(sorted(python_students - excel_students))   # ['Aarav', 'Kabir']
```

---

## 10. Choosing the right collection

| Need | Use | Example |
|------|-----|---------|
| Ordered items that change | **list** `[ ]` | shopping cart |
| Ordered items that never change | **tuple** `( )` | coordinates `(x, y)` |
| Look up values by a name/key | **dict** `{k: v}` | student record, price list |
| Unique items / fast "is it in?" checks | **set** `{ }` | unique visitors, tags |

---

## 11. Example: Simple phone book

```python
phone_book = {
    "Amit": "98765 11111",
    "Neha": "98765 22222",
}

# Add and update
phone_book["Ravi"] = "98765 33333"
phone_book["Amit"] = "98765 99999"

# Search
for name in ["Neha", "Sara"]:
    number = phone_book.get(name)
    if number:
        print(f"{name}: {number}")
    else:
        print(f"{name}: not found")

# Show all, sorted by name
print("\nAll contacts:")
for name in sorted(phone_book):
    print(f"  {name:<6} {phone_book[name]}")
```

**Output:**
```
Neha: 98765 22222
Sara: not found

All contacts:
  Amit   98765 99999
  Neha   98765 22222
  Ravi   98765 33333
```

---

## ✅ Summary

- A **dict** maps unique **keys** to **values**: `d["key"]`, `d.get("key", default)`.
- Add/update with `d[key] = value` or `update()`; delete with `del` or `pop()`.
- Loop with `.items()` to get keys and values together.
- A **list of dicts** is the standard way to hold table-like data.
- `counts[x] = counts.get(x, 0) + 1` is the classic counting pattern.
- A **set** holds unique items; use `|`, `&`, `-`, `^` to combine sets.

---

## 📝 Practice

1. Create a dictionary of 5 countries and their capitals. Print each as `"The capital of India is New Delhi"`.
2. Ask the user for a country and print its capital, or "Not found" if it isn't in the dictionary.
3. Count how many times each **letter** appears in `"mississippi"`. *({'m': 1, 'i': 4, 's': 4, 'p': 2})*
4. Given `marks = {"Aarav": 78, "Diya": 92, "Kabir": 85, "Isha": 64}`, print the student with the highest marks and the class average. *(Diya, 79.75)*
5. Find the common elements between `[1, 2, 3, 4, 5]` and `[4, 5, 6, 7]` using sets. *({4, 5})*
6. Store 3 books as dictionaries (title, author, price) in a list. Print the titles of books that cost more than ₹300.

▶️ Run the example: [`examples/09_dictionaries_and_sets.py`](../examples/09_dictionaries_and_sets.py)

---

[⬅️ Previous: Lists & Tuples](08-lists-and-tuples.md) | [🏠 Home](../README.md) | [Next: Functions ➡️](10-functions.md)
