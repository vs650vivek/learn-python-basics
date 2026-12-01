# Lesson 07: Loops

[⬅️ Previous: Conditions](06-conditions.md) | [🏠 Home](../README.md) | [Next: Lists & Tuples ➡️](08-lists-and-tuples.md)

---

## 🎯 What you will learn

- Why loops are useful
- `for` loops and the `range()` function
- `while` loops
- Controlling loops with `break`, `continue` and `else`
- Nested loops (patterns and tables)
- Useful helpers: `enumerate()` and `zip()`
- Common loop patterns: totals, counting, finding the maximum

---

## 1. Why loops?

Without a loop, printing "Hello" 5 times needs 5 lines. To print it 1,000 times... you get the idea.
A **loop** repeats a block of code automatically.

```python
for i in range(5):
    print("Hello")
```

Python has two kinds of loops:
- **`for`**: repeat for each item in a sequence (or a known number of times)
- **`while`**: repeat **as long as** a condition is True

---

## 2. The `for` loop

```python
for item in sequence:
    # do something with item
```

**Looping over a string:**
```python
for ch in "Hi!":
    print(ch)
```
**Output:**
```
H
i
!
```

**Looping over a list:**
```python
fruits = ["apple", "mango", "banana"]
for fruit in fruits:
    print(f"I like {fruit}")
```
**Output:**
```
I like apple
I like mango
I like banana
```

---

## 3. The `range()` function

`range()` creates a sequence of numbers.

| Call | Numbers produced | Note |
|------|------------------|------|
| `range(5)` | 0, 1, 2, 3, 4 | starts at 0, **stops before** 5 |
| `range(1, 6)` | 1, 2, 3, 4, 5 | start, stop |
| `range(0, 11, 2)` | 0, 2, 4, 6, 8, 10 | start, stop, step |
| `range(10, 0, -1)` | 10, 9, 8, ..., 1 | counting down |
| `range(5, 50, 5)` | 5, 10, 15, ..., 45 | |

```python
for i in range(1, 6):
    print(i, end=" ")
# 1 2 3 4 5
```

**Example: multiplication table**

```python
n = 7
for i in range(1, 11):
    print(f"{n} x {i:2} = {n * i}")
```

**Output:**
```
7 x  1 = 7
7 x  2 = 14
7 x  3 = 21
7 x  4 = 28
7 x  5 = 35
7 x  6 = 42
7 x  7 = 49
7 x  8 = 56
7 x  9 = 63
7 x 10 = 70
```

---

## 4. Common loop patterns

### Pattern 1: Running total (accumulator)

```python
total = 0
for num in range(1, 101):
    total += num
print("Sum of 1 to 100 =", total)     # Sum of 1 to 100 = 5050
```

### Pattern 2: Counting

```python
marks = [45, 82, 30, 67, 91, 28, 55]
passed = 0
for m in marks:
    if m >= 35:
        passed += 1
print(f"{passed} out of {len(marks)} students passed")   # 5 out of 7 students passed
```

### Pattern 3: Finding the maximum

```python
marks = [45, 82, 30, 67, 91, 28, 55]
highest = marks[0]
for m in marks:
    if m > highest:
        highest = m
print("Highest:", highest)    # Highest: 91
```
*(Python has built-in `sum()`, `max()` and `min()` that do this for you, but it's important to understand how they work.)*

### Pattern 4: Building a new string or list

```python
word = "python"
result = ""
for ch in word:
    result = ch + result     # add each character to the front
print(result)                # nohtyp
```

---

## 5. The `while` loop

```python
while condition:
    # repeat while the condition is True
```

```python
count = 1
while count <= 5:
    print("Count:", count)
    count += 1          # ⚠️ don't forget this, or the loop never ends!
print("Done")
```

**Output:**
```
Count: 1
Count: 2
Count: 3
Count: 4
Count: 5
Done
```

> ⚠️ **Infinite loop:** if the condition never becomes False, the loop runs forever. Press `Ctrl + C` in the terminal to stop it.

### When to use `while`?

When you **don't know in advance** how many times to repeat, for example until the user types the right answer:

```python
password = ""
while password != "python123":
    password = input("Enter password: ")
print("Access granted ✅")
```

**Example: how many years to double your money at 8% interest?**

```python
amount = 10000
years = 0
while amount < 20000:
    amount *= 1.08
    years += 1
print(f"It takes {years} years. Final amount: ₹{amount:,.2f}")
```
**Output:** `It takes 10 years. Final amount: ₹21,589.25`

---

## 6. `break` and `continue`

| Keyword | What it does |
|---------|--------------|
| `break` | **Stops** the loop completely |
| `continue` | **Skips** the rest of this round and goes to the next one |

```python
# break: stop at the first number divisible by 7
for n in range(1, 50):
    if n % 7 == 0:
        print("First multiple of 7:", n)
        break
# First multiple of 7: 7
```

```python
# continue: skip odd numbers
for n in range(1, 11):
    if n % 2 != 0:
        continue
    print(n, end=" ")
# 2 4 6 8 10
```

**`while True` with `break`** is a very common pattern for menus:

```python
while True:
    choice = input("Type 'q' to quit: ")
    if choice == "q":
        print("Bye!")
        break
    print(f"You typed: {choice}")
```

### `else` on a loop

A loop's `else` block runs **only if the loop finished without `break`**. Useful for searches:

```python
numbers = [4, 8, 15, 16, 23, 42]
target = 10
for n in numbers:
    if n == target:
        print("Found!")
        break
else:
    print("Not found")     # this runs: 10 is not in the list
```

---

## 7. Nested loops

A loop inside a loop. The inner loop runs completely for **each** round of the outer loop.

```python
for i in range(1, 4):
    for j in range(1, 4):
        print(f"{i * j:3}", end="")
    print()   # new line after each row
```

**Output:**
```
  1  2  3
  2  4  6
  3  6  9
```

**Star pattern:**

```python
rows = 5
for i in range(1, rows + 1):
    print("*" * i)
```

**Output:**
```
*
**
***
****
*****
```

**Pyramid:**

```python
rows = 4
for i in range(1, rows + 1):
    print(" " * (rows - i) + "*" * (2 * i - 1))
```

**Output:**
```
   *
  ***
 *****
*******
```

---

## 8. `enumerate()` and `zip()`

### `enumerate()`: get the index and the item

```python
students = ["Aarav", "Diya", "Kabir"]
for index, name in enumerate(students, start=1):
    print(f"{index}. {name}")
```
**Output:**
```
1. Aarav
2. Diya
3. Kabir
```

### `zip()`: loop over two lists together

```python
names = ["Aarav", "Diya", "Kabir"]
marks = [78, 92, 85]
for name, mark in zip(names, marks):
    print(f"{name}: {mark}")
```
**Output:**
```
Aarav: 78
Diya: 92
Kabir: 85
```

---

## 9. Example: Prime numbers from 1 to 50

A prime number is greater than 1 and divisible only by 1 and itself.

```python
primes = []
for num in range(2, 51):
    for divisor in range(2, int(num ** 0.5) + 1):
        if num % divisor == 0:
            break           # found a divisor → not prime
    else:
        primes.append(num)  # loop finished without break → prime

print(primes)
print("Count:", len(primes))
```

**Output:**
```
[2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]
Count: 15
```

---

## 10. Example: Digit sum and reverse of a number

```python
number = 4721
total = 0
reverse = 0
n = number
while n > 0:
    digit = n % 10           # last digit
    total += digit
    reverse = reverse * 10 + digit
    n //= 10                 # remove the last digit
print(f"Sum of digits of {number} = {total}")   # 14
print(f"Reverse of {number} = {reverse}")       # 1274
```

---

## ✅ Summary

- `for` loops go through each item of a sequence; `range(start, stop, step)` makes number sequences (stop is **not** included).
- `while` loops repeat while a condition is True; always update something so the loop can end.
- `break` exits the loop; `continue` skips to the next round; a loop's `else` runs if there was no `break`.
- Nested loops are great for tables and patterns.
- `enumerate()` gives index + item; `zip()` pairs items from two lists.

---

## 📝 Practice

1. Print all numbers from **1 to 20** that are divisible by 3. *(3 6 9 12 15 18)*
2. Calculate the **factorial** of 6 (6 × 5 × 4 × 3 × 2 × 1) with a loop. *(720)*
3. Print the **first 10 Fibonacci numbers**: 0, 1, 1, 2, 3, 5, ... *(0 1 1 2 3 5 8 13 21 34)*
4. Ask the user to enter numbers until they type `0`, then print the sum of all numbers entered.
5. Count how many times the letter `"a"` appears in `"banana and mango"` without using `.count()`. *(5)*
6. Print this pattern:
   ```
   1
   1 2
   1 2 3
   1 2 3 4
   ```
7. Write a guessing game: the secret number is 7; keep asking until the user guesses it, then print how many tries it took.

▶️ Run the example: [`examples/07_loops.py`](../examples/07_loops.py)

---

[⬅️ Previous: Conditions](06-conditions.md) | [🏠 Home](../README.md) | [Next: Lists & Tuples ➡️](08-lists-and-tuples.md)
