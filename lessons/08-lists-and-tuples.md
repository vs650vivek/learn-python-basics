# Lesson 08: Lists & Tuples

[⬅️ Previous: Loops](07-loops.md) | [🏠 Home](../README.md) | [Next: Dictionaries & Sets ➡️](09-dictionaries-and-sets.md)

---

## 🎯 What you will learn

- Creating lists and accessing items (indexing and slicing)
- Changing lists: add, insert, remove, update
- Useful list functions and methods: `len`, `sum`, `max`, `sort`, `count`, `index` ...
- Looping through lists
- Copying lists safely
- **List comprehensions**: building lists in one line
- Nested lists (tables)
- **Tuples**: lists that can't change, and unpacking

---

## 1. What is a list?

A **list** stores **many values in one variable**, in order. Use square brackets `[ ]` and separate items with commas.

```python
fruits = ["apple", "mango", "banana"]
marks = [78, 92, 85, 64]
mixed = ["Ravi", 25, 5.8, True]     # a list can hold different types
empty = []

print(fruits)        # ['apple', 'mango', 'banana']
print(len(marks))    # 4
print(type(fruits))  # <class 'list'>
```

**Lists are:**
- **Ordered**: items keep their position
- **Changeable (mutable)**: you can add, remove and modify items
- **Allow duplicates**: `[1, 1, 2]` is fine

---

## 2. Accessing items

Indexing and slicing work exactly like strings (Lesson 05):

```python
colors = ["red", "green", "blue", "yellow", "purple"]
#           0       1        2        3         4
#          -5      -4       -3       -2        -1

print(colors[0])      # red
print(colors[-1])     # purple
print(colors[1:3])    # ['green', 'blue']
print(colors[:2])     # ['red', 'green']
print(colors[::-1])   # ['purple', 'yellow', 'blue', 'green', 'red']
```

---

## 3. Changing a list

### Update an item
```python
colors = ["red", "green", "blue"]
colors[1] = "orange"
print(colors)     # ['red', 'orange', 'blue']
```

### Add items

| Method | What it does | Example |
|--------|--------------|---------|
| `append(x)` | Add **one** item at the end | `colors.append("pink")` |
| `insert(i, x)` | Add an item at position `i` | `colors.insert(0, "white")` |
| `extend(list)` | Add **many** items at the end | `colors.extend(["gold", "silver"])` |

```python
cart = ["milk"]
cart.append("bread")
cart.insert(0, "eggs")
cart.extend(["rice", "dal"])
print(cart)    # ['eggs', 'milk', 'bread', 'rice', 'dal']
```

### Remove items

| Method | What it does | Example |
|--------|--------------|---------|
| `remove(x)` | Remove the **first** item equal to `x` | `cart.remove("milk")` |
| `pop()` | Remove and **return** the last item | `last = cart.pop()` |
| `pop(i)` | Remove and return the item at index `i` | `first = cart.pop(0)` |
| `del list[i]` | Delete by index (or slice) | `del cart[1]` |
| `clear()` | Remove everything | `cart.clear()` |

```python
cart = ['eggs', 'milk', 'bread', 'rice', 'dal']
cart.remove("milk")
print(cart)           # ['eggs', 'bread', 'rice', 'dal']
item = cart.pop()
print(item, cart)     # dal ['eggs', 'bread', 'rice']
del cart[0]
print(cart)           # ['bread', 'rice']
```

> ⚠️ `remove()` raises a `ValueError` if the item is not in the list. Check first with `if x in my_list:`.

---

## 4. Useful functions and methods

```python
marks = [78, 92, 85, 64, 92]

print(len(marks))          # 5
print(sum(marks))          # 411
print(max(marks))          # 92
print(min(marks))          # 64
print(sum(marks) / len(marks))   # 82.2 (average)
print(marks.count(92))     # 2
print(marks.index(85))     # 2 (position of the first 85)
print(85 in marks)         # True
```

### Sorting

```python
nums = [5, 2, 9, 1, 7]

nums.sort()                  # sorts the list itself (in place)
print(nums)                  # [1, 2, 5, 7, 9]

nums.sort(reverse=True)
print(nums)                  # [9, 7, 5, 2, 1]

original = [5, 2, 9, 1, 7]
new_list = sorted(original)  # returns a NEW sorted list
print(original)              # [5, 2, 9, 1, 7]  (unchanged)
print(new_list)              # [1, 2, 5, 7, 9]

names = ["kabir", "Zara", "aarav", "Diya"]
print(sorted(names))                 # ['Diya', 'Zara', 'aarav', 'kabir']  (capitals come first!)
print(sorted(names, key=str.lower))  # ['aarav', 'Diya', 'kabir', 'Zara']  (ignore case)
print(sorted(["banana", "kiwi", "apple"], key=len))   # ['kiwi', 'apple', 'banana'] (by length)
```

### Reversing
```python
nums = [1, 2, 3]
nums.reverse()
print(nums)    # [3, 2, 1]
```

> ⚠️ `sort()`, `reverse()`, `append()` etc. change the list and return **`None`**. Don't write `nums = nums.sort()`; that sets `nums` to `None`!

---

## 5. Looping through lists

```python
expenses = [1200, 450, 3000, 800]

for amount in expenses:
    print(f"₹{amount}")

# with index
for i, amount in enumerate(expenses, start=1):
    print(f"Expense {i}: ₹{amount}")

# total of expenses above 1000
big_total = 0
for amount in expenses:
    if amount > 1000:
        big_total += amount
print("Big expenses total:", big_total)    # 4200
```

---

## 6. Copying lists (important!)

```python
a = [1, 2, 3]
b = a          # ❌ NOT a copy: b and a are the SAME list
b.append(4)
print(a)       # [1, 2, 3, 4]   ← a changed too!
```

To make a real, independent copy:

```python
a = [1, 2, 3]
b = a.copy()   # or: b = a[:]  or  b = list(a)
b.append(4)
print(a)       # [1, 2, 3]
print(b)       # [1, 2, 3, 4]
```

---

## 7. List comprehensions

A short, readable way to build a new list from another sequence.

```python
[expression for item in sequence]
[expression for item in sequence if condition]
```

```python
# Squares of 1 to 5
squares = [n ** 2 for n in range(1, 6)]
print(squares)       # [1, 4, 9, 16, 25]

# The same with a normal loop:
squares = []
for n in range(1, 6):
    squares.append(n ** 2)
```

**More examples:**

```python
nums = [12, 7, 3, 18, 25, 4]

evens = [n for n in nums if n % 2 == 0]
print(evens)                         # [12, 18, 4]

names = ["amit", "neha", "ravi"]
print([name.title() for name in names])   # ['Amit', 'Neha', 'Ravi']

prices = [100, 250, 80]
with_gst = [round(p * 1.18, 2) for p in prices]
print(with_gst)                      # [118.0, 295.0, 94.4]

marks = [45, 82, 30, 67]
results = ["Pass" if m >= 35 else "Fail" for m in marks]
print(results)                       # ['Pass', 'Pass', 'Fail', 'Pass']
```

---

## 8. Nested lists (lists of lists)

Great for tables, like rows in a spreadsheet.

```python
students = [
    ["Aarav", 78, 85],
    ["Diya", 92, 88],
    ["Kabir", 65, 70],
]

print(students[1])        # ['Diya', 92, 88]
print(students[1][0])     # Diya
print(students[2][1])     # 65

for name, maths, science in students:
    total = maths + science
    print(f"{name:<6} Maths={maths} Science={science} Total={total}")
```

**Output:**
```
['Diya', 92, 88]
Diya
65
Aarav  Maths=78 Science=85 Total=163
Diya   Maths=92 Science=88 Total=180
Kabir  Maths=65 Science=70 Total=135
```

---

## 9. Tuples

A **tuple** is like a list, but it **cannot be changed** (immutable). Use round brackets `( )`.

```python
point = (10, 20)
colors = ("red", "green", "blue")
single = ("only",)        # a one-item tuple needs a trailing comma!

print(colors[0])          # red
print(len(colors))        # 3
colors[0] = "pink"        # ❌ TypeError: 'tuple' object does not support item assignment
```

**When to use a tuple?**
- For data that **should not change**: coordinates, RGB colours, days of the week, database records
- Tuples are slightly faster and safer than lists
- Tuples can be used as dictionary keys (lists can't)

Tuple methods: only `count()` and `index()`.

### Unpacking

```python
person = ("Neha", 28, "Delhi")
name, age, city = person
print(name)     # Neha
print(city)     # Delhi

# Functions often return tuples
def min_max(numbers):
    return min(numbers), max(numbers)

low, high = min_max([4, 9, 1, 7])
print(low, high)   # 1 9

# Use * to collect "the rest"
first, *rest = [1, 2, 3, 4]
print(first, rest)   # 1 [2, 3, 4]
```

### List vs tuple

| | List | Tuple |
|---|------|-------|
| Syntax | `[1, 2, 3]` | `(1, 2, 3)` |
| Changeable? | ✅ Yes | ❌ No |
| Methods | Many | `count`, `index` |
| Use for | Collections that grow/change | Fixed records |

---

## 10. Example: Student marks analysis

```python
names = ["Aarav", "Diya", "Kabir", "Isha", "Rohan", "Meera"]
marks = [53, 69, 66, 64, 51, 73]

average = sum(marks) / len(marks)
top_index = marks.index(max(marks))
above_avg = [n for n, m in zip(names, marks) if m > average]

print(f"Class average : {average:.2f}")
print(f"Highest       : {max(marks)} ({names[top_index]})")
print(f"Lowest        : {min(marks)} ({names[marks.index(min(marks))]})")
print(f"Above average : {', '.join(above_avg)}")

print("\nRanking:")
ranking = sorted(zip(marks, names), reverse=True)
for rank, (mark, name) in enumerate(ranking, start=1):
    print(f"{rank}. {name:<6} {mark}")
```

**Output:**
```
Class average : 62.67
Highest       : 73 (Meera)
Lowest        : 51 (Rohan)
Above average : Diya, Kabir, Isha, Meera

Ranking:
1. Meera  73
2. Diya   69
3. Kabir  66
4. Isha   64
5. Aarav  53
6. Rohan  51
```

---

## ✅ Summary

- Lists `[ ]` are ordered, changeable collections; tuples `( )` are ordered and **unchangeable**.
- Add with `append`, `insert`, `extend`; remove with `remove`, `pop`, `del`.
- `len`, `sum`, `max`, `min`, `sorted` work on lists; `list.sort()` sorts in place and returns `None`.
- `b = a` does **not** copy a list; use `a.copy()`.
- List comprehensions: `[expr for x in seq if condition]`.
- Unpack tuples: `name, age = ("Neha", 28)`.

---

## 📝 Practice

1. Create a list of 5 cities. Add one at the end, insert one at the start, remove the third one, and print the final list.
2. Given `nums = [3, 8, 1, 9, 4, 7]`, print the sum, average, largest and smallest. *(32, 5.33, 9, 1)*
3. Remove duplicates from `[1, 2, 2, 3, 4, 4, 4, 5]` while keeping the order. *(Hint: loop and add only if not already in a new list → [1, 2, 3, 4, 5])*
4. Use a list comprehension to get all numbers from 1 to 30 divisible by 3 or 5.
5. Given `words = ["python", "is", "awesome"]`, create a list of their lengths. *([6, 2, 7])*
6. Find the **second largest** number in `[45, 12, 78, 34, 78, 56]`. *(56)*
7. Store 3 products as tuples `(name, price)` in a list and print the total price.

▶️ Run the example: [`examples/08_lists_and_tuples.py`](../examples/08_lists_and_tuples.py)

---

[⬅️ Previous: Loops](07-loops.md) | [🏠 Home](../README.md) | [Next: Dictionaries & Sets ➡️](09-dictionaries-and-sets.md)
