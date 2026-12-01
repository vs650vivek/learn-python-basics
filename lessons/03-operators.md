# Lesson 03: Operators

[⬅️ Previous: Variables & Data Types](02-variables-and-data-types.md) | [🏠 Home](../README.md) | [Next: Input, Output & Type Conversion ➡️](04-input-output-and-type-conversion.md)

---

## 🎯 What you will learn

- Arithmetic operators: `+ - * / // % **`
- Operator precedence (which operation happens first)
- Assignment shortcuts: `+=`, `-=`, `*=` ...
- Comparison operators: `== != > < >= <=`
- Logical operators: `and`, `or`, `not`
- Membership (`in`) and identity (`is`) operators

---

## 1. Arithmetic operators

| Operator | Name | Example | Result |
|----------|------|---------|--------|
| `+` | Addition | `10 + 3` | `13` |
| `-` | Subtraction | `10 - 3` | `7` |
| `*` | Multiplication | `10 * 3` | `30` |
| `/` | Division (always a float) | `10 / 3` | `3.3333333333333335` |
| `//` | Floor division (whole-number part) | `10 // 3` | `3` |
| `%` | Modulus (remainder) | `10 % 3` | `1` |
| `**` | Power (exponent) | `10 ** 3` | `1000` |

```python
a = 17
b = 5
print(a + b)    # 22
print(a - b)    # 12
print(a * b)    # 85
print(a / b)    # 3.4
print(a // b)   # 3
print(a % b)    # 2
print(a ** 2)   # 289
```

### `//` and `%` are very useful

```python
total_minutes = 135
hours = total_minutes // 60      # 2
minutes = total_minutes % 60     # 15
print(hours, "hours and", minutes, "minutes")   # 2 hours and 15 minutes
```

**Even or odd?** A number is even if the remainder after dividing by 2 is 0:

```python
print(14 % 2)   # 0 → even
print(15 % 2)   # 1 → odd
```

**Last digit of a number:** `1234 % 10` → `4`.

### Square roots with `**`

```python
print(25 ** 0.5)    # 5.0
print(8 ** (1/3))   # 2.0 (cube root)
```

---

## 2. Operator precedence

Python follows the maths rule **PEMDAS / BODMAS**:

| Priority | Operator |
|----------|----------|
| 1 (highest) | `()` brackets |
| 2 | `**` power |
| 3 | `-x` (negative sign) |
| 4 | `*` `/` `//` `%` (left to right) |
| 5 | `+` `-` (left to right) |
| 6 | comparisons `== != > < >= <=` |
| 7 | `not` |
| 8 | `and` |
| 9 (lowest) | `or` |

```python
print(2 + 3 * 4)        # 14  (multiply first)
print((2 + 3) * 4)      # 20  (brackets first)
print(2 ** 3 ** 2)      # 512 (power goes right to left: 3**2 = 9, then 2**9)
print(-3 ** 2)          # -9  (power before the minus sign: -(3**2))
print(10 - 4 - 3)       # 3   (left to right)
```

> 💡 Note: `-3 ** 2` is `-9` in Python, while in Excel `=-3^2` gives `9`. When in doubt, **use brackets**: `(-3) ** 2` → `9`.

---

## 3. Assignment operators

Shortcuts to update a variable:

| Operator | Example | Same as |
|----------|---------|---------|
| `=` | `x = 5` | |
| `+=` | `x += 3` | `x = x + 3` |
| `-=` | `x -= 3` | `x = x - 3` |
| `*=` | `x *= 3` | `x = x * 3` |
| `/=` | `x /= 3` | `x = x / 3` |
| `//=` | `x //= 3` | `x = x // 3` |
| `%=` | `x %= 3` | `x = x % 3` |
| `**=` | `x **= 3` | `x = x ** 3` |

```python
balance = 1000
balance += 500     # deposit
balance -= 200     # withdrawal
balance *= 1.05    # 5% interest
print(balance)     # 1365.0
```

> Python has **no** `++` or `--` operators. Use `count += 1`.

---

## 4. Comparison operators

Comparisons return `True` or `False`.

| Operator | Meaning | Example | Result |
|----------|---------|---------|--------|
| `==` | Equal to | `5 == 5` | `True` |
| `!=` | Not equal to | `5 != 3` | `True` |
| `>` | Greater than | `5 > 3` | `True` |
| `<` | Less than | `5 < 3` | `False` |
| `>=` | Greater than or equal | `5 >= 5` | `True` |
| `<=` | Less than or equal | `3 <= 2` | `False` |

> ⚠️ `=` **assigns** a value; `==` **compares** two values. Mixing them up is a very common mistake.

```python
age = 20
print(age >= 18)          # True
print(age == 18)          # False

# Strings can be compared too (case-sensitive!)
print("apple" == "apple") # True
print("Apple" == "apple") # False
print("apple" < "banana") # True (alphabetical order)

# Chained comparisons (very Pythonic!)
marks = 75
print(60 <= marks < 80)   # True  (same as 60 <= marks and marks < 80)
```

---

## 5. Logical operators: `and`, `or`, `not`

| Operator | Result is `True` when... | Example | Result |
|----------|--------------------------|---------|--------|
| `and` | **both** sides are True | `True and False` | `False` |
| `or` | **at least one** side is True | `True or False` | `True` |
| `not` | reverses the value | `not True` | `False` |

**Truth table:**

| A | B | A and B | A or B | not A |
|---|---|---------|--------|-------|
| True | True | True | True | False |
| True | False | False | True | False |
| False | True | False | True | True |
| False | False | False | False | True |

```python
age = 22
has_ticket = True
is_vip = False

print(age >= 18 and has_ticket)   # True  - adult with a ticket
print(has_ticket or is_vip)       # True  - one is enough
print(not is_vip)                 # True
```

**Real example: loan eligibility**

```python
salary = 45000
credit_score = 720
existing_loans = 1

eligible = salary >= 30000 and credit_score >= 700 and existing_loans < 2
print("Eligible for loan:", eligible)   # Eligible for loan: True
```

---

## 6. Membership operators: `in`, `not in`

Check whether a value is **inside** a string, list, etc.

```python
print("a" in "banana")              # True
print("Py" in "Python")             # True
print("java" in "Python")           # False

fruits = ["apple", "mango", "banana"]
print("mango" in fruits)            # True
print("grapes" not in fruits)       # True
```

---

## 7. Identity operators: `is`, `is not`

`is` checks whether two names point to the **same object** in memory. For beginners, the main use is checking for `None`:

```python
result = None
print(result is None)       # True
print(result is not None)   # False
```

> ⚠️ Use `==` to compare **values** (numbers, strings, lists). Use `is` mainly for `None`, `True` and `False`.

---

## 8. Example: Shopping bill calculator

```python
# Prices
notebook_price = 60
pen_price = 15
bag_price = 850

# Quantities
notebooks = 5
pens = 10
bags = 1

subtotal = notebook_price * notebooks + pen_price * pens + bag_price * bags
discount = subtotal * 10 / 100 if subtotal > 1000 else 0
after_discount = subtotal - discount
gst = after_discount * 0.18
total = after_discount + gst

print("Subtotal:", subtotal)
print("Discount:", discount)
print("GST (18%):", round(gst, 2))
print("Total to pay:", round(total, 2))
print("Free delivery?", total >= 1000)
```

**Output:**
```
Subtotal: 1300
Discount: 130.0
GST (18%): 210.6
Total to pay: 1380.6
Free delivery? True
```

*(The line `discount = ... if ... else 0` is a one-line `if` called a conditional expression. You will learn it properly in Lesson 06.)*

---

## ✅ Summary

- Arithmetic: `+ - * /` plus `//` (floor division), `%` (remainder) and `**` (power).
- `/` always gives a float; use brackets to control the order of operations.
- `x += 1` is short for `x = x + 1`.
- `==` compares, `=` assigns. Comparisons return `True` / `False`.
- `and` (both), `or` (either), `not` (reverse).
- `in` checks membership; `is` is mainly for `None`.

---

## 📝 Practice

1. Convert **500 seconds** into minutes and seconds using `//` and `%`. *(8 minutes 20 seconds)*
2. Find the result without running it, then check: `5 + 2 * 3 ** 2`. *(23)*
3. Write a program that checks if the number `2026` is even. *(True)*
4. A person can drive if age ≥ 18 **and** has a licence. Write the expression for `age = 17`, `has_licence = True`. *(False)*
5. Calculate the area of a circle with radius 7 using `3.14159 * r ** 2`, rounded to 2 decimals. *(153.94)*
6. Check if the letter `"z"` is in the word `"puzzle"`. *(True)*

▶️ Run the example: [`examples/03_operators.py`](../examples/03_operators.py)

---

[⬅️ Previous: Variables & Data Types](02-variables-and-data-types.md) | [🏠 Home](../README.md) | [Next: Input, Output & Type Conversion ➡️](04-input-output-and-type-conversion.md)
