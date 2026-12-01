"""Lesson 13: Error handling."""


def safe_divide(a, b):
    try:
        result = a / b
    except ZeroDivisionError:
        print("Cannot divide by zero.")
        return None
    else:
        return result
    finally:
        print(f"--- finished dividing {a} by {b} ---")


print(safe_divide(10, 2))
print(safe_divide(5, 0))

# converting text safely
for text in ["42", "3.5", "abc"]:
    try:
        print(text, "->", int(text))
    except ValueError as error:
        print(text, "-> ValueError:", error)

# several exception types
data = {"apple": 120}
fruits = ["apple", "mango"]
for action in [lambda: fruits[5], lambda: data["kiwi"], lambda: "Age: " + 25]:
    try:
        action()
    except (IndexError, KeyError, TypeError) as e:
        print(f"{type(e).__name__}: {e}")


# raising errors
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

# file errors
try:
    with open("this_file_does_not_exist.txt", encoding="utf-8") as f:
        f.read()
except FileNotFoundError as e:
    print("File problem:", e.strerror)


# custom exception
class InsufficientBalanceError(Exception):
    """Raised when a withdrawal is larger than the balance."""


try:
    raise InsufficientBalanceError("Need ₹500 more.")
except InsufficientBalanceError as e:
    print("Transaction failed:", e)


# input validation (simulated answers, so the example runs without typing)
def parse_age(text):
    age = int(text)               # may raise ValueError
    if not 1 <= age <= 120:
        raise ValueError("Age must be between 1 and 120.")
    return age


for answer in ["twenty", "150", "25"]:
    try:
        print("Valid age:", parse_age(answer))
    except ValueError as e:
        print(f"'{answer}' rejected: {e}")
