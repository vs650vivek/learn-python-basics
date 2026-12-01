# Lesson 02: Variables & Data Types

[⬅️ Previous: Introduction & Setup](01-introduction-and-setup.md) | [🏠 Home](../README.md) | [Next: Operators ➡️](03-operators.md)

---

## 🎯 What you will learn

- What a variable is and how to create one
- Rules and good habits for naming variables
- The basic data types: `int`, `float`, `str`, `bool` and `None`
- How to check a type with `type()`
- Multiple assignment, swapping, and constants

---

## 1. What is a variable?

A **variable** is a **name that stores a value**, like a labelled box.

```python
name = "Priya"
age = 25
```

```
  name            age
┌─────────┐   ┌──────┐
│ "Priya" │   │  25  │
└─────────┘   └──────┘
```

- `=` is the **assignment operator**. It means "store the value on the right in the name on the left". It does **not** mean "equals" as in maths.
- You don't need to declare the type; Python works it out automatically.

**Using variables:**

```python
name = "Priya"
age = 25
print(name)
print(age)
print(name, "is", age, "years old")
```

**Output:**
```
Priya
25
Priya is 25 years old
```

> 💡 `print()` puts a **space** between items separated by commas.

### Changing a variable

A variable can be given a new value at any time (that's why it's called *variable*):

```python
score = 10
print(score)    # 10
score = 15
print(score)    # 15
score = score + 5
print(score)    # 20
```

`score = score + 5` means: take the current value of `score` (15), add 5, and store the result (20) back in `score`.

---

## 2. Naming rules

✅ **Allowed**
- Letters, numbers and underscore `_`
- Must **start with a letter or `_`**
- Case-sensitive: `age`, `Age` and `AGE` are three different variables

❌ **Not allowed**
- Starting with a number: `2name`
- Spaces: `my name`
- Special characters: `my-name`, `price$`
- Python keywords: `if`, `for`, `class`, `True`, `def`, `return`, `import`, ...

| Name | Valid? |
|------|--------|
| `student_name` | ✅ |
| `total2` | ✅ |
| `_count` | ✅ |
| `2nd_place` | ❌ starts with a number |
| `first name` | ❌ has a space |
| `class` | ❌ keyword |

### Good habits (PEP 8 style)

- Use **snake_case**: lowercase words joined by underscores: `monthly_salary`, `total_marks`.
- Use **meaningful names**: `price` is better than `p`; `student_count` is better than `x`.
- Constants (values that should not change) are written in **UPPER_CASE**: `GST_RATE = 0.18`.

---

## 3. Data types

Every value in Python has a **type**. The basic ones are:

| Type | Name | Examples | Used for |
|------|------|----------|----------|
| `int` | Integer | `25`, `-7`, `0`, `1000000` | Whole numbers |
| `float` | Floating-point number | `3.14`, `-0.5`, `99.0` | Numbers with decimals |
| `str` | String | `"Hello"`, `'Mumbai'`, `"123"` | Text |
| `bool` | Boolean | `True`, `False` | Yes/No values |
| `NoneType` | None | `None` | "No value" / empty |

### Check the type with `type()`

```python
print(type(25))        # <class 'int'>
print(type(3.14))      # <class 'float'>
print(type("Hello"))   # <class 'str'>
print(type(True))      # <class 'bool'>
print(type(None))      # <class 'NoneType'>
print(type("25"))      # <class 'str'>   ← in quotes, so it's text!
```

---

## 4. Integers (`int`)

```python
students = 40
temperature = -3
population = 1_400_000_000   # underscores make big numbers readable

print(students + 5)    # 45
print(population)      # 1400000000
```

Python integers can be **as big as you like**:

```python
print(2 ** 100)   # 1267650600228229401496703205376
```

---

## 5. Floats (`float`)

```python
price = 99.99
pi = 3.14159
height_m = 1.75

print(price * 2)    # 199.98
print(10 / 4)       # 2.5   ← division always gives a float
print(10 / 2)       # 5.0   ← even when the result is whole
```

> ⚠️ **Floats are not always exact** because computers store them in binary:
> ```python
> print(0.1 + 0.2)          # 0.30000000000000004
> print(round(0.1 + 0.2, 2))  # 0.3
> ```
> This is normal in every programming language. Use `round()` when showing results.

---

## 6. Strings (`str`)

Strings are text inside **single** or **double** quotes. Both work the same.

```python
city = "Pune"
country = 'India'
message = "It's a sunny day"         # use double quotes when the text has '
quote = 'He said "Hello"'            # use single quotes when the text has "

multi_line = """This text
goes over
three lines."""
print(multi_line)
```

**Output:**
```
This text
goes over
three lines.
```

**Joining strings** with `+` and repeating with `*`:

```python
first = "Amit"
last = "Sharma"
full = first + " " + last
print(full)          # Amit Sharma
print("-" * 20)      # --------------------
print(len(full))     # 11  (number of characters)
```

Strings are covered in detail in Lesson 05.

---

## 7. Booleans (`bool`)

A boolean has only two values: **`True`** or **`False`** (capital T and F).

```python
is_student = True
has_license = False

print(10 > 5)      # True
print(10 == 5)     # False
print(type(10 > 5))   # <class 'bool'>
```

Booleans are the basis of decisions (`if` statements) in Lesson 06.

---

## 8. `None`: no value

`None` means "nothing here yet" or "no value".

```python
middle_name = None
print(middle_name)        # None
print(middle_name is None)   # True
```

---

## 9. Multiple assignment and swapping

```python
# Several variables in one line
x, y, z = 10, 20, 30
print(x, y, z)          # 10 20 30

# Same value to several variables
a = b = c = 0
print(a, b, c)          # 0 0 0

# Swap two variables (Python makes this easy!)
x, y = y, x
print(x, y)             # 20 10
```

---

## 10. Dynamic typing

A variable can hold a value of **any type**, and the type can change:

```python
item = 42
print(type(item))   # <class 'int'>
item = "forty-two"
print(type(item))   # <class 'str'>
```

This is flexible, but for clean code, try to keep each variable holding one kind of data.

---

## 11. Example: Store and display a student profile

```python
# Student profile
student_name = "Kavya Menon"
roll_number = 114
class_name = "10-B"
percentage = 61.0
is_passed = True
SCHOOL = "Green Valley School"   # constant

print("School:", SCHOOL)
print("Name:", student_name)
print("Roll No:", roll_number)
print("Class:", class_name)
print("Percentage:", percentage)
print("Passed:", is_passed)
print("Type of percentage:", type(percentage))
```

**Output:**
```
School: Green Valley School
Name: Kavya Menon
Roll No: 114
Class: 10-B
Percentage: 61.0
Passed: True
Type of percentage: <class 'float'>
```

---

## ⚠️ Common mistakes

| Mistake | Problem | Fix |
|---------|---------|-----|
| `print(Name)` after `name = "Ali"` | `NameError`: Python is case-sensitive | Use the exact same name |
| `age = "25"` then `age + 5` | `TypeError`: "25" is text | Use `age = 25` (no quotes) or `int(age)` |
| `true` / `false` | `NameError` | Write `True` / `False` |
| `1st_value = 5` | `SyntaxError` | Names cannot start with a number |

---

## ✅ Summary

- A **variable** is a name for a value: `name = value`.
- Use **snake_case** and meaningful names; UPPER_CASE for constants.
- Basic types: `int`, `float`, `str`, `bool`, `None`. Check with `type()`.
- `"25"` (str) is not the same as `25` (int).
- `x, y = y, x` swaps two variables.

---

## 📝 Practice

1. Create variables for your name, age, city and height (in metres). Print them with labels.
2. Print the type of each variable you created.
3. Create `a = 7` and `b = 3`. Swap them in one line and print them.
4. Which of these names are invalid: `my_var`, `my-var`, `_temp`, `3d`, `for`, `Total`? *(Invalid: `my-var`, `3d`, `for`)*
5. What does `print(type(7 / 7))` show, and why? *(`<class 'float'>`: `/` always returns a float)*

▶️ Run the example: [`examples/02_variables_and_data_types.py`](../examples/02_variables_and_data_types.py)

---

[⬅️ Previous: Introduction & Setup](01-introduction-and-setup.md) | [🏠 Home](../README.md) | [Next: Operators ➡️](03-operators.md)
