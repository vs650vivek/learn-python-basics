# Lesson 10: Functions

[⬅️ Previous: Dictionaries & Sets](09-dictionaries-and-sets.md) | [🏠 Home](../README.md) | [Next: Modules & Packages ➡️](11-modules-and-packages.md)

---

## 🎯 What you will learn

- What functions are and why we use them
- Defining and calling functions with `def`
- Parameters and arguments (positional, keyword, default)
- Returning values with `return`
- Variable scope: local vs global
- `*args` and `**kwargs`
- Docstrings and type hints
- `lambda` functions, and using functions with `sorted()`, `map()`, `filter()`
- A first look at recursion

---

## 1. What is a function?

A **function** is a **named block of code** that does one job. You write it once and use (call) it as many times as you like.

You have already used many built-in functions: `print()`, `len()`, `input()`, `sum()`, `max()`, `round()`.

**Why write your own functions?**
- ♻️ **Reuse**: don't repeat the same code
- 📦 **Organise**: break a big program into small, understandable pieces
- 🐛 **Easier to fix**: fix a bug in one place
- 🧪 **Easier to test**

---

## 2. Defining and calling a function

```python
def function_name(parameters):
    """Optional description (docstring)."""
    # code
    return result      # optional
```

```python
def greet():
    print("Hello!")
    print("Welcome to Python.")

greet()     # calling the function
greet()     # call it again
```

**Output:**
```
Hello!
Welcome to Python.
Hello!
Welcome to Python.
```

> ⚠️ Defining a function does **nothing** by itself. The code runs only when you **call** it with `()`. And you must define a function **before** calling it.

---

## 3. Parameters and arguments

**Parameters** are the input names in the definition. **Arguments** are the actual values you pass when calling.

```python
def greet(name):              # name is a parameter
    print(f"Hello, {name}!")

greet("Priya")                # "Priya" is an argument
greet("Rahul")
```

**Output:**
```
Hello, Priya!
Hello, Rahul!
```

### Multiple parameters

```python
def introduce(name, age, city):
    print(f"{name} is {age} years old and lives in {city}.")

introduce("Neha", 28, "Delhi")                    # positional: order matters
introduce(city="Pune", name="Ravi", age=31)       # keyword: order doesn't matter
```

**Output:**
```
Neha is 28 years old and lives in Delhi.
Ravi is 31 years old and lives in Pune.
```

### Default values

```python
def make_tea(sugar=1, milk=True):
    milk_text = "with milk" if milk else "without milk"
    print(f"Tea with {sugar} spoon(s) of sugar, {milk_text}.")

make_tea()                  # Tea with 1 spoon(s) of sugar, with milk.
make_tea(2)                 # Tea with 2 spoon(s) of sugar, with milk.
make_tea(0, milk=False)     # Tea with 0 spoon(s) of sugar, without milk.
```

> ⚠️ Parameters with defaults must come **after** those without: `def f(a, b=2)` ✅, `def f(a=1, b)` ❌.

---

## 4. Returning values

`print()` only **shows** a value. `return` **gives the value back** to the caller so you can store it and use it later.

```python
def add(a, b):
    return a + b

result = add(5, 3)
print(result)               # 8
print(add(10, 20) * 2)      # 60
total = add(add(1, 2), 3)   # functions can be combined
print(total)                # 6
```

### `print` vs `return`

```python
def area_print(l, w):
    print(l * w)

def area_return(l, w):
    return l * w

x = area_print(4, 5)    # prints 20
print(x)                # None  ← nothing was returned!

y = area_return(4, 5)   # prints nothing
print(y)                # 20
print(y + 10)           # 30  ← you can use the value
```

> 💡 **Rule of thumb:** functions that *calculate* should **return**; let the caller decide whether to print.

### `return` ends the function immediately

```python
def check_age(age):
    if age < 0:
        return "Invalid age"
    if age >= 18:
        return "Adult"
    return "Minor"

print(check_age(25))   # Adult
print(check_age(-5))   # Invalid age
```

### Returning several values

```python
def stats(numbers):
    return min(numbers), max(numbers), sum(numbers) / len(numbers)

low, high, avg = stats([45, 82, 30, 67, 91])
print(low, high, avg)     # 30 91 63.0
```
(It actually returns a **tuple**, which we unpack into three variables.)

---

## 5. Scope: local and global variables

A variable created **inside** a function is **local**: it exists only inside that function.

```python
def calculate():
    result = 100        # local variable
    print("Inside:", result)

calculate()             # Inside: 100
print(result)           # ❌ NameError: name 'result' is not defined
```

Variables created **outside** functions are **global**: functions can read them.

```python
GST_RATE = 0.18         # global constant

def price_with_gst(price):
    return price * (1 + GST_RATE)    # reading a global is fine

print(price_with_gst(1000))   # 1180.0
```

> 💡 Avoid changing global variables inside functions (it's possible with the `global` keyword, but it makes code confusing). Pass values in as **parameters** and get results out with **return**.

---

## 6. `*args` and `**kwargs`: any number of arguments

```python
def total(*numbers):              # numbers becomes a tuple
    return sum(numbers)

print(total(1, 2))                # 3
print(total(10, 20, 30, 40))      # 100
```

```python
def profile(**details):           # details becomes a dictionary
    for key, value in details.items():
        print(f"{key}: {value}")

profile(name="Asha", city="Chennai", job="Engineer")
```

**Output:**
```
name: Asha
city: Chennai
job: Engineer
```

---

## 7. Docstrings and type hints

Good functions explain themselves:

```python
def calculate_emi(principal: float, annual_rate: float, years: int) -> float:
    """Return the monthly EMI for a loan.

    principal   -- loan amount in rupees
    annual_rate -- yearly interest rate in percent, e.g. 8.5
    years       -- loan duration in years
    """
    r = annual_rate / 12 / 100          # monthly rate
    n = years * 12                      # number of months
    return principal * r * (1 + r) ** n / ((1 + r) ** n - 1)


emi = calculate_emi(500000, 8.5, 5)
print(f"Monthly EMI: ₹{emi:,.2f}")      # Monthly EMI: ₹10,258.27
help(calculate_emi)                     # shows the docstring
```

- The **docstring** (text in triple quotes right after `def`) describes what the function does.
- **Type hints** (`principal: float`, `-> float`) document the expected types. Python does not enforce them, but editors use them to help you.

---

## 8. Lambda functions

A **lambda** is a small, nameless, one-line function.

```python
lambda parameters: expression
```

```python
square = lambda x: x ** 2
print(square(6))     # 36
```

Lambdas are mostly used as a quick argument to other functions:

```python
students = [("Aarav", 78), ("Diya", 92), ("Kabir", 85)]

# Sort by marks (the second item of each tuple)
by_marks = sorted(students, key=lambda s: s[1], reverse=True)
print(by_marks)   # [('Diya', 92), ('Kabir', 85), ('Aarav', 78)]
```

### `map()` and `filter()`

```python
prices = [100, 250, 80, 400]

with_gst = list(map(lambda p: round(p * 1.18, 2), prices))
print(with_gst)       # [118.0, 295.0, 94.4, 472.0]

expensive = list(filter(lambda p: p > 150, prices))
print(expensive)      # [250, 400]
```

> 💡 List comprehensions often do the same job more readably:
> `[round(p * 1.18, 2) for p in prices]` and `[p for p in prices if p > 150]`.

---

## 9. Recursion (a function that calls itself)

```python
def factorial(n):
    if n <= 1:                  # base case: stops the recursion
        return 1
    return n * factorial(n - 1) # recursive case

print(factorial(5))   # 120   (5 × 4 × 3 × 2 × 1)
```

How it works: `factorial(5)` = 5 × `factorial(4)` = 5 × 4 × `factorial(3)` ... until `factorial(1)` returns 1.

> ⚠️ Every recursive function needs a **base case**, or it will call itself forever and crash with `RecursionError`.

---

## 10. Example: A small grading system built from functions

```python
def average(marks):
    """Return the average of a list of marks."""
    return sum(marks) / len(marks)


def grade(avg):
    """Convert an average mark into a grade."""
    if avg >= 70:
        return "A"
    elif avg >= 60:
        return "B"
    elif avg >= 50:
        return "C"
    return "D"


def has_passed(marks, pass_mark=35):
    """A student passes if every mark is at least pass_mark."""
    return min(marks) >= pass_mark


def report_line(name, marks):
    avg = average(marks)
    result = "Pass" if has_passed(marks) else "Fail"
    return f"{name:<15} Avg: {avg:5.1f}  Grade: {grade(avg)}  {result}"


students = {
    "Aarav Mehta":  [40, 35, 79, 71, 41],
    "Meera Pillai": [49, 80, 90, 89, 55],
    "Rohan Iyer":   [34, 97, 29, 39, 58],
    "Sara Thomas":  [77, 61, 86, 64, 82],
}

for name, marks in students.items():
    print(report_line(name, marks))
```

**Output:**
```
Aarav Mehta     Avg:  53.2  Grade: C  Pass
Meera Pillai    Avg:  72.6  Grade: A  Pass
Rohan Iyer      Avg:  51.4  Grade: C  Fail
Sara Thomas     Avg:  74.0  Grade: A  Pass
```

Each function does **one small job**, and `report_line` combines them. That is good program design!

---

## ⚠️ Common mistakes

| Mistake | Fix |
|---------|-----|
| Forgetting `()` when calling: `greet` | `greet()` |
| Using `print` when you need the value later | Use `return` |
| Calling a function before defining it | Put `def` above the call |
| Wrong number of arguments → `TypeError` | Match the parameters (or use defaults) |
| Using a mutable default: `def add(item, lst=[])` | Use `lst=None` and create the list inside |

---

## ✅ Summary

- Define with `def name(params):`, call with `name(args)`.
- Arguments can be positional, keyword (`name="x"`), or use **default** values.
- `return` sends a value back (and ends the function); without it, a function returns `None`.
- Variables inside a function are **local**.
- `*args` collects extra positional arguments; `**kwargs` collects keyword arguments.
- Write **docstrings**; use `lambda` for tiny throw-away functions.

---

## 📝 Practice

1. Write `is_even(n)` that returns `True` or `False`.
2. Write `celsius_to_fahrenheit(c)` and print the result for 0, 37 and 100. *(32.0, 98.6, 212.0)*
3. Write `count_vowels(text)` that returns the number of vowels. *("Hello World" → 3)*
4. Write `largest(a, b, c)` that returns the biggest of three numbers without using `max()`.
5. Write `simple_interest(principal, rate, years=1)` with a default of 1 year. *(simple_interest(10000, 8) → 800.0)*
6. Write `is_palindrome(word)` that ignores upper/lower case. *("Madam" → True)*
7. Write `fizzbuzz(n)` that returns "Fizz" for multiples of 3, "Buzz" for multiples of 5, "FizzBuzz" for both, otherwise the number as a string. Print results for 1 to 15.

▶️ Run the example: [`examples/10_functions.py`](../examples/10_functions.py)

---

[⬅️ Previous: Dictionaries & Sets](09-dictionaries-and-sets.md) | [🏠 Home](../README.md) | [Next: Modules & Packages ➡️](11-modules-and-packages.md)
