# Lesson 06: Conditions (if / elif / else)

[⬅️ Previous: Strings](05-strings.md) | [🏠 Home](../README.md) | [Next: Loops ➡️](07-loops.md)

---

## 🎯 What you will learn

- Making decisions with `if`
- Two choices with `if ... else`
- Many choices with `if ... elif ... else`
- Combining conditions with `and`, `or`, `not`
- Nested conditions
- One-line conditions (conditional expressions)
- Truthy/falsy values in conditions
- Bonus: `match` statements (Python 3.10+)

---

## 1. The `if` statement

```python
if condition:
    # code that runs only when the condition is True
```

**Rules:**
1. The line ends with a **colon `:`**.
2. The code inside is **indented** (4 spaces).
3. When the indentation ends, the `if` block ends.

```python
temperature = 38

if temperature > 35:
    print("It's very hot today!")
    print("Drink plenty of water.")

print("Have a nice day.")   # always runs (not indented)
```

**Output:**
```
It's very hot today!
Drink plenty of water.
Have a nice day.
```

Change `temperature` to `25` and only "Have a nice day." is printed.

---

## 2. `if ... else`: two choices

```python
age = 16

if age >= 18:
    print("You can vote.")
else:
    print("You cannot vote yet.")
    print(f"Wait {18 - age} more years.")
```

**Output:**
```
You cannot vote yet.
Wait 2 more years.
```

**Example: even or odd**

```python
number = 27
if number % 2 == 0:
    print(f"{number} is even")
else:
    print(f"{number} is odd")
```
**Output:** `27 is odd`

---

## 3. `if ... elif ... else`: many choices

`elif` means "else if". Python checks the conditions **from top to bottom** and runs **only the first block** whose condition is True.

```python
marks = 82

if marks >= 90:
    grade = "A+"
elif marks >= 75:
    grade = "A"
elif marks >= 60:
    grade = "B"
elif marks >= 35:
    grade = "C"
else:
    grade = "F"

print(f"Marks: {marks}, Grade: {grade}")
```

**Output:** `Marks: 82, Grade: A`

**How it works for 82:**
```
82 >= 90 ?  No
82 >= 75 ?  Yes → grade = "A"   (stop checking!)
```

> ⚠️ **Order matters.** If you check `marks >= 35` first, every student who passed would get "C". Always go from the **most specific / highest** condition to the lowest.

> 💡 You can have as many `elif`s as you need. `else` is optional and always goes last.

---

## 4. Combining conditions

```python
age = 25
has_id = True

if age >= 18 and has_id:
    print("Entry allowed")
```

```python
day = "Sunday"
if day == "Saturday" or day == "Sunday":
    print("Weekend! 🎉")

# Shorter with 'in':
if day in ("Saturday", "Sunday"):
    print("Weekend! 🎉")
```

```python
is_raining = False
if not is_raining:
    print("Let's go for a walk.")
```

**Ranges with chained comparisons:**

```python
bmi = 22.9
if 18.5 <= bmi < 25:
    print("Normal weight")
```

---

## 5. Nested conditions

An `if` inside another `if`:

```python
has_account = True
balance = 3000
withdraw = 5000

if has_account:
    if withdraw <= balance:
        balance -= withdraw
        print(f"Withdrawn ₹{withdraw}. Balance: ₹{balance}")
    else:
        print("Insufficient balance.")
else:
    print("Please open an account first.")
```

**Output:** `Insufficient balance.`

> 💡 Too much nesting makes code hard to read. Often you can flatten it with `and` or `elif`.

---

## 6. One-line conditions (conditional expression)

```python
value_if_true if condition else value_if_false
```

```python
age = 20
status = "Adult" if age >= 18 else "Minor"
print(status)     # Adult

marks = 30
print("Pass" if marks >= 35 else "Fail")   # Fail
```

Use this only for **simple** choices between two values.

---

## 7. Truthy and falsy values in conditions

Any value can be used as a condition. Empty or zero values count as **False**:

| Falsy (count as False) | Truthy (count as True) |
|------------------------|------------------------|
| `0`, `0.0` | any other number |
| `""` (empty string) | `"hello"`, `" "` |
| `[]`, `()`, `{}` (empty collections) | `[1, 2]`, `{"a": 1}` |
| `None`, `False` | `True` |

```python
name = input("Enter your name: ").strip()

if name:                 # same as: if name != ""
    print(f"Hello, {name}!")
else:
    print("You didn't enter a name.")
```

---

## 8. The `pass` statement

A block can't be empty. Use `pass` as a placeholder:

```python
if score > 100:
    pass   # TODO: handle this later
```

---

## 9. Bonus: `match` statement *(Python 3.10+)*

`match` compares one value against several patterns, similar to `switch` in other languages.

```python
command = "stop"

match command:
    case "start":
        print("Starting the engine...")
    case "stop":
        print("Stopping the engine.")
    case "pause" | "wait":           # | means OR
        print("Pausing.")
    case _:                          # _ means "anything else"
        print("Unknown command.")
```

**Output:** `Stopping the engine.`

---

## 10. Example: Electricity bill calculator

Slab rates (example):

| Units | Rate per unit |
|-------|---------------|
| First 100 | ₹3 |
| Next 100 (101–200) | ₹5 |
| Above 200 | ₹7 |

```python
units = 250

if units <= 100:
    bill = units * 3
elif units <= 200:
    bill = 100 * 3 + (units - 100) * 5
else:
    bill = 100 * 3 + 100 * 5 + (units - 200) * 7

fixed_charge = 50
total = bill + fixed_charge

print(f"Units consumed : {units}")
print(f"Energy charge  : ₹{bill}")
print(f"Fixed charge   : ₹{fixed_charge}")
print(f"Total bill     : ₹{total}")

if total > 1000:
    print("⚠️ High usage! Try to save electricity.")
```

**Output:**
```
Units consumed : 250
Energy charge  : ₹1150
Fixed charge   : ₹50
Total bill     : ₹1200
⚠️ High usage! Try to save electricity.
```

---

## 11. Example: Leap year checker

A year is a leap year if it is divisible by 4, **except** century years, which must be divisible by 400.

```python
year = 2028

if (year % 4 == 0 and year % 100 != 0) or year % 400 == 0:
    print(f"{year} is a leap year")
else:
    print(f"{year} is not a leap year")
```

| year | Output |
|------|--------|
| 2028 | 2028 is a leap year |
| 2026 | 2026 is not a leap year |
| 1900 | 1900 is not a leap year |
| 2000 | 2000 is a leap year |

---

## ⚠️ Common mistakes

| Mistake | Fix |
|---------|-----|
| Forgetting the colon: `if x > 5` | `if x > 5:` |
| Using `=` instead of `==`: `if x = 5:` | `if x == 5:` |
| Wrong indentation | Indent the block consistently with 4 spaces |
| `if day == "Sat" or "Sun":` (always True!) | `if day == "Sat" or day == "Sun":` or `if day in ("Sat", "Sun"):` |
| Comparing input text with a number: `if input() == 5` | `if int(input()) == 5` |

---

## ✅ Summary

- `if` runs code only when a condition is True; end it with `:` and indent the block.
- `elif` adds more conditions; `else` catches everything else. Only the **first** True block runs.
- Combine conditions with `and`, `or`, `not`; use `in` for "one of these values".
- `x if condition else y` is a one-line choice.
- Empty/zero values are falsy.

---

## 📝 Practice

1. Ask for a number and print whether it is **positive**, **negative** or **zero**.
2. Ask for three numbers and print the **largest** (without using `max()`).
3. Write a program that takes a **total purchase amount** and applies: 20% discount above ₹5,000, 10% above ₹2,000, otherwise no discount. *(₹6,000 → pay ₹4,800)*
4. Check if a character is a **vowel** or a **consonant**.
5. Take a person's **age** and print the ticket price: under 5 → free, 5–17 → ₹100, 18–59 → ₹200, 60+ → ₹120.
6. Using the electricity slabs above, what is the total bill for **150 units**? *(₹600)*

▶️ Run the example: [`examples/06_conditions.py`](../examples/06_conditions.py)

---

[⬅️ Previous: Strings](05-strings.md) | [🏠 Home](../README.md) | [Next: Loops ➡️](07-loops.md)
