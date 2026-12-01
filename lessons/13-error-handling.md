# Lesson 13: Error Handling

[⬅️ Previous: File Handling](12-file-handling.md) | [🏠 Home](../README.md) | [Next: Classes & Objects ➡️](14-classes-and-objects.md)

---

## 🎯 What you will learn

- The difference between **syntax errors** and **exceptions**
- The most common exception types and what causes them
- Reading a **traceback**
- Handling errors with `try` / `except`
- Using `else` and `finally`
- Raising your own errors with `raise`
- Validating user input in a loop
- Creating a custom exception

---

## 1. Two kinds of errors

### Syntax errors: the code is not valid Python

Python can't even start running the program.

```python
print("Hello"        # SyntaxError: '(' was never closed
if x > 5             # SyntaxError: expected ':'
```

**Fix:** correct the code (missing brackets, quotes, colons, wrong indentation).

### Exceptions: errors that happen while the program runs

The code is valid, but something goes wrong at run time:

```python
age = int("twenty")     # ValueError
print(10 / 0)           # ZeroDivisionError
```

If an exception is not handled, the program **crashes** and shows a traceback.

---

## 2. Common exceptions

| Exception | Cause | Example |
|-----------|-------|---------|
| `ValueError` | Right type, but invalid value | `int("abc")` |
| `TypeError` | Wrong type for the operation | `"Age: " + 25` |
| `ZeroDivisionError` | Dividing by zero | `10 / 0` |
| `NameError` | Using a name that doesn't exist | `print(totl)` |
| `IndexError` | List index out of range | `[1, 2, 3][5]` |
| `KeyError` | Dictionary key doesn't exist | `{"a": 1}["b"]` |
| `AttributeError` | Object doesn't have that method/attribute | `"hello".push("!")` |
| `FileNotFoundError` | File doesn't exist | `open("missing.txt")` |
| `ModuleNotFoundError` | Module not installed / misspelt | `import pandaz` |
| `IndentationError` | Wrong indentation | |

---

## 3. Reading a traceback

```python
def divide(a, b):
    return a / b

print(divide(10, 0))
```

**Output:**
```
Traceback (most recent call last):
  File "calc.py", line 4, in <module>
    print(divide(10, 0))
          ~~~~~~^^^^^^^
  File "calc.py", line 2, in divide
    return a / b
           ~~^~~
ZeroDivisionError: division by zero
```

*(The `~~~^^^` markers that point at the problem appear in Python 3.11 and newer.)*

**How to read it:**
1. Start at the **bottom**: `ZeroDivisionError: division by zero` tells you **what** happened.
2. Just above it: **where** it happened (`line 2, in divide`).
3. Going up shows **how the program got there** (line 4 called `divide`).

---

## 4. `try` and `except`

Put risky code inside `try`. If an error happens, Python jumps to `except` instead of crashing.

```python
try:
    # code that might fail
except ErrorType:
    # what to do if it fails
```

```python
try:
    number = int(input("Enter a number: "))
    print(f"Double is {number * 2}")
except ValueError:
    print("That's not a valid number!")

print("Program continues...")
```

**Running it:**
```
Enter a number: abc
That's not a valid number!
Program continues...
```

### Handling several error types

```python
try:
    a = int(input("Enter a: "))
    b = int(input("Enter b: "))
    print(f"a / b = {a / b}")
except ValueError:
    print("Please enter whole numbers only.")
except ZeroDivisionError:
    print("b cannot be zero.")
```

Several types in one `except`:
```python
except (ValueError, ZeroDivisionError):
    print("Invalid input.")
```

### Getting the error message with `as`

```python
try:
    result = 10 / 0
except ZeroDivisionError as error:
    print("Something went wrong:", error)
# Something went wrong: division by zero
```

### Catching any exception

```python
try:
    risky_operation()
except Exception as e:
    print(f"Unexpected error: {type(e).__name__}: {e}")
```

> ⚠️ Catch **specific** exceptions whenever you can. Catching everything (`except Exception`, or a bare `except:`) can hide real bugs. Never leave an `except` block that silently does nothing.

---

## 5. `else` and `finally`

```python
try:
    # risky code
except SomeError:
    # runs if an error happened
else:
    # runs only if NO error happened
finally:
    # ALWAYS runs (error or not), good for clean-up
```

```python
def safe_divide(a, b):
    try:
        result = a / b
    except ZeroDivisionError:
        print("Cannot divide by zero.")
        return None
    else:
        print("Division successful.")
        return result
    finally:
        print("--- calculation finished ---")

print(safe_divide(10, 2))
print(safe_divide(5, 0))
```

**Output:**
```
Division successful.
--- calculation finished ---
5.0
Cannot divide by zero.
--- calculation finished ---
None
```

---

## 6. Raising your own errors: `raise`

Use `raise` when your function receives a value that doesn't make sense:

```python
def set_age(age):
    if age < 0 or age > 150:
        raise ValueError(f"Invalid age: {age}")
    return age

try:
    set_age(-5)
except ValueError as e:
    print("Error:", e)      # Error: Invalid age: -5
```

```python
def withdraw(balance, amount):
    if amount <= 0:
        raise ValueError("Amount must be positive.")
    if amount > balance:
        raise ValueError(f"Insufficient funds: balance is ₹{balance}.")
    return balance - amount

for amt in [500, -100, 9000]:
    try:
        print("New balance:", withdraw(5000, amt))
    except ValueError as e:
        print("Error:", e)
```

**Output:**
```
New balance: 4500
Error: Amount must be positive.
Error: Insufficient funds: balance is ₹5000.
```

---

## 7. Validating input in a loop (very useful pattern)

Keep asking until the user enters something valid:

```python
def get_int(prompt, minimum=None, maximum=None):
    """Ask until the user enters a whole number in the allowed range."""
    while True:
        try:
            value = int(input(prompt))
        except ValueError:
            print("  ❌ Please enter a whole number.")
            continue
        if minimum is not None and value < minimum:
            print(f"  ❌ Must be at least {minimum}.")
        elif maximum is not None and value > maximum:
            print(f"  ❌ Must be at most {maximum}.")
        else:
            return value

age = get_int("Enter your age: ", 1, 120)
print(f"Thanks! You are {age}.")
```

**Running it:**
```
Enter your age: twenty
  ❌ Please enter a whole number.
Enter your age: 150
  ❌ Must be at most 120.
Enter your age: 25
Thanks! You are 25.
```

---

## 8. Handling file errors

```python
filename = "data.txt"
try:
    with open(filename, encoding="utf-8") as f:
        content = f.read()
except FileNotFoundError:
    print(f"Sorry, '{filename}' was not found.")
except PermissionError:
    print(f"You don't have permission to read '{filename}'.")
else:
    print(f"Read {len(content)} characters.")
```

---

## 9. Custom exceptions

For bigger programs, you can create your own exception types by **inheriting** from `Exception` (inheritance is explained in Lesson 14):

```python
class InsufficientBalanceError(Exception):
    """Raised when a withdrawal is larger than the balance."""
    pass

def withdraw(balance, amount):
    if amount > balance:
        raise InsufficientBalanceError(f"Need ₹{amount - balance} more.")
    return balance - amount

try:
    withdraw(1000, 1500)
except InsufficientBalanceError as e:
    print("Transaction failed:", e)    # Transaction failed: Need ₹500 more.
```

---

## 10. EAFP vs LBYL

Two styles of dealing with possible problems:

```python
data = {"name": "Asha"}

# LBYL: "Look Before You Leap" (check first)
if "age" in data:
    print(data["age"])
else:
    print("No age")

# EAFP: "Easier to Ask Forgiveness than Permission" (try, then handle)
try:
    print(data["age"])
except KeyError:
    print("No age")
```

Both are fine. Python programmers often prefer **EAFP** for things that usually work, like opening a file or converting input.

---

## ✅ Summary

- **Syntax errors** stop the program from starting; **exceptions** happen while it runs.
- Read tracebacks from the **bottom up**.
- `try` / `except` handles errors; catch **specific** exception types.
- `else` runs when there was no error; `finally` always runs.
- `raise ValueError("message")` signals invalid input in your own functions.
- A `while True` + `try` loop is the standard way to validate user input.

---

## 📝 Practice

1. Ask the user for two numbers and divide them. Handle both `ValueError` and `ZeroDivisionError` with friendly messages.
2. Given `fruits = ["apple", "mango"]`, ask for an index and print the fruit. Handle `IndexError` and `ValueError`.
3. Write `get_price(prices, item)` that returns the price from a dictionary, or prints "Item not found" using `try` / `except KeyError`.
4. Write a function `check_password(pw)` that raises a `ValueError` if the password is shorter than 8 characters or has no digit.
5. Ask the user for a file name and print how many lines it has; print a friendly message if the file doesn't exist.
6. Using `get_int()` from this lesson, ask for marks in 3 subjects (each 0–100) and print the average.

▶️ Run the example: [`examples/13_error_handling.py`](../examples/13_error_handling.py)

---

[⬅️ Previous: File Handling](12-file-handling.md) | [🏠 Home](../README.md) | [Next: Classes & Objects ➡️](14-classes-and-objects.md)
