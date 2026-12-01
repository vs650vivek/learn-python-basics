# Lesson 04: Input, Output & Type Conversion

[⬅️ Previous: Operators](03-operators.md) | [🏠 Home](../README.md) | [Next: Strings ➡️](05-strings.md)

---

## 🎯 What you will learn

- Everything about `print()`: `sep`, `end`, escape characters
- **f-strings**: the best way to mix text and values
- Formatting numbers: decimals, commas, percentages, alignment
- Getting input from the user with `input()`
- Converting between types: `int()`, `float()`, `str()`, `bool()`

---

## 1. `print()` in detail

```python
print("Hello")                 # Hello
print("A", "B", "C")           # A B C   (space between items)
print("A", "B", "C", sep="-")  # A-B-C   (custom separator)
print("A", "B", "C", sep="")   # ABC
print()                        # prints an empty line
```

### `end`: what comes after the line

By default `print()` ends with a new line. Change it with `end`:

```python
print("Loading", end="")
print("...", end="")
print("Done!")
```

**Output:**
```
Loading...Done!
```

### Escape characters

| Code | Meaning | Example | Output |
|------|---------|---------|--------|
| `\n` | New line | `print("Line1\nLine2")` | Line1 *(new line)* Line2 |
| `\t` | Tab | `print("Name\tAge")` | Name    Age |
| `\"` | Double quote | `print("He said \"Hi\"")` | He said "Hi" |
| `\'` | Single quote | `print('It\'s fine')` | It's fine |
| `\\` | Backslash | `print("C:\\Users")` | C:\Users |

> 💡 For Windows paths, use a **raw string** (prefix `r`) so backslashes are not treated as escape codes: `r"C:\Users\new_folder"`.

---

## 2. f-strings: the best way to format output

Put an **`f`** before the quotes and write variables (or any expression) inside **`{ }`**:

```python
name = "Rahul"
age = 28
city = "Pune"

print(f"My name is {name}, I am {age} years old and I live in {city}.")
print(f"Next year I will be {age + 1}.")
print(f"My name has {len(name)} letters.")
```

**Output:**
```
My name is Rahul, I am 28 years old and I live in Pune.
Next year I will be 29.
My name has 5 letters.
```

**Why f-strings?** Compare:

```python
print("Total: " + str(250) + " rupees")   # joining: messy, needs str()
print("Total:", 250, "rupees")            # commas: OK, but adds spaces
print(f"Total: {250} rupees")             # f-string: clean ✅
```

### Formatting numbers inside f-strings

Add a **format code** after a colon `:` inside the braces.

| Code | Meaning | Example | Output |
|------|---------|---------|--------|
| `:.2f` | 2 decimal places | `f"{3.14159:.2f}"` | `3.14` |
| `:.0f` | No decimals (rounded) | `f"{99.6:.0f}"` | `100` |
| `:,` | Thousands separator | `f"{1500000:,}"` | `1,500,000` |
| `:,.2f` | Both | `f"{1234567.891:,.2f}"` | `1,234,567.89` |
| `:.1%` | Percentage | `f"{0.256:.1%}"` | `25.6%` |
| `:05d` | Pad with zeros to width 5 | `f"{42:05d}"` | `00042` |
| `:>10` | Right-align in 10 characters | `f"{'Hi':>10}"` | `        Hi` |
| `:<10` | Left-align in 10 characters | `f"{'Hi':<10}\|"` | `Hi        \|` |
| `:^10` | Centre in 10 characters | `f"{'Hi':^10}"` | `    Hi    ` |
| `=` (debug) | Show name and value | `f"{age=}"` | `age=28` |

**Example: a neat receipt**

```python
items = [("Notebook", 5, 60), ("Pen", 10, 15), ("School Bag", 1, 850)]

print(f"{'Item':<12}{'Qty':>5}{'Price':>8}{'Amount':>10}")
print("-" * 35)
for name, qty, price in items:
    print(f"{name:<12}{qty:>5}{price:>8}{qty * price:>10,}")
print("-" * 35)
print(f"{'Total':<25}{1300:>10,}")
```

**Output:**
```
Item          Qty   Price    Amount
-----------------------------------
Notebook        5      60       300
Pen            10      15       150
School Bag      1     850       850
-----------------------------------
Total                         1,300
```

*(The `for` loop is explained in Lesson 07. For now, just notice how alignment makes columns line up.)*

---

## 3. Getting input: `input()`

`input()` shows a message, waits for the user to type something and press `Enter`, and returns what they typed.

```python
name = input("What is your name? ")
print(f"Hello, {name}! Welcome to Python.")
```

**Running it:**
```
What is your name? Neha
Hello, Neha! Welcome to Python.
```

> ⚠️ **`input()` ALWAYS returns a string**, even if the user types a number!

```python
age = input("Enter your age: ")   # user types 25
print(type(age))                  # <class 'str'>
print(age + 1)                    # ❌ TypeError: can only concatenate str (not "int") to str
```

The solution is **type conversion**.

---

## 4. Type conversion (casting)

| Function | Converts to | Example | Result |
|----------|-------------|---------|--------|
| `int()` | Integer | `int("25")` | `25` |
| | | `int(9.99)` | `9` (cuts off decimals, does **not** round) |
| `float()` | Float | `float("3.5")` | `3.5` |
| | | `float(7)` | `7.0` |
| `str()` | String | `str(100)` | `"100"` |
| `bool()` | Boolean | `bool(0)`, `bool("")` | `False` |
| | | `bool(5)`, `bool("hi")` | `True` |
| `round()` | Rounded number | `round(9.99)` | `10` |
| | | `round(3.14159, 2)` | `3.14` |

### Convert input to numbers

```python
age = int(input("Enter your age: "))           # 25 → 25 (int)
height = float(input("Enter height in m: "))   # 1.75 → 1.75 (float)

print(f"In 5 years you will be {age + 5}.")
print(f"Your height in cm is {height * 100:.0f}.")
```

**Running it:**
```
Enter your age: 25
Enter height in m: 1.75
In 5 years you will be 30.
Your height in cm is 175.
```

### Conversion errors

```python
int("hello")     # ❌ ValueError: invalid literal for int() with base 10: 'hello'
int("3.5")       # ❌ ValueError (use float("3.5") first, then int())
int(float("3.5"))   # ✅ 3
```

In Lesson 13 you will learn to handle these errors with `try` / `except` so your program doesn't crash.

### Truthy and falsy values

`bool()` follows a simple rule. These are **False** ("falsy"):
`0`, `0.0`, `""` (empty string), `[]` (empty list), `{}` (empty dict), `None`, `False`.
**Everything else is True** ("truthy"). This will be useful in `if` statements.

---

## 5. Example: Simple interest calculator

```python
print("=== Simple Interest Calculator ===")

principal = float(input("Enter principal amount (₹): "))
rate = float(input("Enter annual interest rate (%): "))
years = int(input("Enter time (years): "))

interest = principal * rate * years / 100
total = principal + interest

print()
print(f"Principal : ₹{principal:,.2f}")
print(f"Interest  : ₹{interest:,.2f}")
print(f"Total     : ₹{total:,.2f}")
```

**Running it:**
```
=== Simple Interest Calculator ===
Enter principal amount (₹): 50000
Enter annual interest rate (%): 7.5
Enter time (years): 3

Principal : ₹50,000.00
Interest  : ₹11,250.00
Total     : ₹61,250.00
```

---

## 6. Example: BMI calculator

```python
weight = float(input("Weight (kg): "))
height = float(input("Height (m): "))

bmi = weight / height ** 2
print(f"Your BMI is {bmi:.1f}")
```

**Running it:**
```
Weight (kg): 70
Height (m): 1.75
Your BMI is 22.9
```

---

## ⚠️ Common mistakes

| Mistake | Fix |
|---------|-----|
| Forgetting `f` before the string: `"Hello {name}"` prints `{name}` literally | `f"Hello {name}"` |
| Doing maths on `input()` directly | Wrap it: `int(input(...))` or `float(input(...))` |
| `"Age: " + 25` | `"Age: " + str(25)` or `f"Age: {25}"` |
| Expecting `int(9.99)` to give 10 | `int()` truncates; use `round(9.99)` |

---

## ✅ Summary

- `print()` accepts many values; `sep` and `end` customise the output.
- **f-strings** (`f"... {value} ..."`) are the cleanest way to build text; format codes like `:.2f`, `:,` and `:.1%` make numbers look professional.
- `input()` always returns a **string**; convert with `int()` or `float()`.
- `int()` truncates, `round()` rounds. Invalid conversions raise `ValueError`.

---

## 📝 Practice

1. Ask the user for their name and favourite colour, then print: `Hi Asha, blue is a great colour!`
2. Ask for two numbers and print their sum, difference, product and quotient (quotient with 2 decimals).
3. Ask for a temperature in Celsius and convert it to Fahrenheit: `F = C * 9/5 + 32`. *(37 °C → 98.6 °F)*
4. Print the number `9876543.2109` with a thousands separator and 2 decimal places. *(9,876,543.21)*
5. Ask for the price of an item and a discount percentage; print the final price. *(₹2,000 with 15% off → ₹1,700.00)*
6. What do these print? `int("42") + 8`, `str(42) + "8"`, `bool("False")` *(50, 428, True: a non-empty string is truthy!)*

▶️ Run the example: [`examples/04_input_output.py`](../examples/04_input_output.py)

---

[⬅️ Previous: Operators](03-operators.md) | [🏠 Home](../README.md) | [Next: Strings ➡️](05-strings.md)
