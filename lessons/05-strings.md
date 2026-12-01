# Lesson 05: Strings

[⬅️ Previous: Input, Output & Type Conversion](04-input-output-and-type-conversion.md) | [🏠 Home](../README.md) | [Next: Conditions ➡️](06-conditions.md)

---

## 🎯 What you will learn

- Indexing: getting one character
- Slicing: getting part of a string
- Strings are **immutable**
- The most useful string methods: `upper`, `lower`, `strip`, `replace`, `split`, `join`, `find`, `count`, `startswith` ...
- Checking strings: `isdigit`, `isalpha`, ...
- Looping through a string

---

## 1. Indexing: one character at a time

Each character in a string has a position number called an **index**. **Indexes start at 0.**

```
 String:    P   y   t   h   o   n
 Index:     0   1   2   3   4   5
 Negative: -6  -5  -4  -3  -2  -1
```

```python
word = "Python"
print(word[0])     # P   (first character)
print(word[3])     # h
print(word[-1])    # n   (last character)
print(word[-2])    # o   (second last)
print(len(word))   # 6
print(word[6])     # ❌ IndexError: string index out of range
```

> 💡 The last index is always `len(word) - 1`. Negative indexes count from the end; `-1` is the easiest way to get the last character.

---

## 2. Slicing: part of a string

```
text[start : stop : step]
```

- `start`: where to begin (included). Default: beginning.
- `stop`: where to end (**not included**). Default: the end.
- `step`: how many to jump. Default: 1.

```python
text = "Hello, World"
#       0123456789 11

print(text[0:5])    # Hello      (index 0 to 4)
print(text[7:12])   # World
print(text[:5])     # Hello      (from the start)
print(text[7:])     # World      (to the end)
print(text[-5:])    # World      (last 5 characters)
print(text[:])      # Hello, World  (a full copy)
print(text[::2])    # Hlo ol     (every 2nd character)
print(text[::-1])   # dlroW ,olleH  (reversed!)
```

> 💡 Slicing never gives an `IndexError`: `"Hi"[0:100]` simply returns `"Hi"`.

**Practical examples:**

```python
pan = "ABCDE1234F"
print(pan[:5])        # ABCDE  (first 5 letters)
print(pan[5:9])       # 1234

phone = "9876543210"
print("******" + phone[-4:])   # ******3210  (mask a number)

date = "2026-08-15"
year, month, day = date[:4], date[5:7], date[8:]
print(day, month, year)        # 15 08 2026
```

---

## 3. Strings are immutable

You **cannot change** a character inside a string:

```python
name = "Ravi"
name[0] = "D"     # ❌ TypeError: 'str' object does not support item assignment
```

Instead, create a **new** string:

```python
name = "D" + name[1:]
print(name)       # Davi
```

String methods (below) also always **return a new string**; they never change the original.

```python
city = "mumbai"
city.upper()          # returns "MUMBAI" but city is unchanged
print(city)           # mumbai
city = city.upper()   # save the result
print(city)           # MUMBAI
```

---

## 4. Changing case

```python
s = "pYthon PROgramming"
print(s.upper())       # PYTHON PROGRAMMING
print(s.lower())       # python programming
print(s.title())       # Python Programming
print(s.capitalize())  # Python programming
print(s.swapcase())    # PyTHON proGRAMMING
```

> 💡 To compare text without worrying about case, convert both sides: `answer.lower() == "yes"`.

---

## 5. Removing spaces: `strip`

User input often has extra spaces at the start or end.

```python
raw = "   Neha Gupta   "
print(f"[{raw.strip()}]")    # [Neha Gupta]
print(f"[{raw.lstrip()}]")   # [Neha Gupta   ]   (left only)
print(f"[{raw.rstrip()}]")   # [   Neha Gupta]   (right only)

print("###Sale###".strip("#"))   # Sale  (remove specific characters)
```

---

## 6. Finding and counting

```python
sentence = "Python is easy and Python is powerful"

print(sentence.find("is"))         # 7    (index of the first match)
print(sentence.find("Java"))       # -1   (not found)
print(sentence.count("Python"))    # 2
print("easy" in sentence)          # True
print(sentence.startswith("Py"))   # True
print(sentence.endswith("ful"))    # True
```

> `index()` works like `find()` but raises an error if the text is not found.

---

## 7. Replacing: `replace`

```python
msg = "I like tea. Tea is great."
print(msg.replace("tea", "coffee"))        # I like coffee. Tea is great.  (case-sensitive)
print(msg.replace("a", "@"))               # I like te@. Te@ is gre@t.
print("98765-43210".replace("-", ""))      # 9876543210
print("a,b,c,d".replace(",", ";", 2))      # a;b;c,d  (only the first 2)
```

---

## 8. Splitting and joining (very important!)

### `split()`: string → list

```python
sentence = "Python is fun to learn"
words = sentence.split()          # split on spaces
print(words)                      # ['Python', 'is', 'fun', 'to', 'learn']
print(len(words))                 # 5 (word count!)

csv_line = "Amit,Sales,Mumbai,48000"
parts = csv_line.split(",")
print(parts)                      # ['Amit', 'Sales', 'Mumbai', '48000']
print(parts[2])                   # Mumbai

full_name = "Ravi Kumar"
first, last = full_name.split()
print(first)                      # Ravi
```

### `join()`: list → string

```python
words = ["Python", "is", "fun"]
print(" ".join(words))      # Python is fun
print("-".join(words))      # Python-is-fun
print(", ".join(["apple", "mango", "banana"]))   # apple, mango, banana
```

> 💡 Read `" ".join(words)` as: "join the words, with a space between them".

---

## 9. Checking what a string contains

These methods return `True` or `False`:

| Method | True when the string... | `"123"` | `"abc"` | `"abc123"` | `"   "` |
|--------|-------------------------|---------|---------|------------|---------|
| `isdigit()` | has only digits | True | False | False | False |
| `isalpha()` | has only letters | False | True | False | False |
| `isalnum()` | has only letters/digits | True | True | True | False |
| `isspace()` | has only whitespace | False | False | False | True |
| `isupper()` / `islower()` | is all upper/lower case | False | False / True | False / True | False |

**Example: validate a PIN code**

```python
pin = "411001"
print(pin.isdigit() and len(pin) == 6)    # True
```

---

## 10. Looping through a string

```python
for letter in "India":
    print(letter)
```

**Output:**
```
I
n
d
i
a
```

**Count the vowels:**

```python
text = "Programming in Python"
vowels = 0
for ch in text.lower():
    if ch in "aeiou":
        vowels += 1
print("Vowels:", vowels)    # Vowels: 5
```

*(Loops and `if` are covered in detail in Lessons 06 and 07.)*

---

## 11. Other useful tricks

```python
print("ha" * 3)                 # hahaha
print("=" * 30)                 # a line of 30 = signs
print("Python".center(20, "*")) # *******Python*******
print("42".zfill(5))            # 00042
print(ord("A"), chr(66))        # 65 B  (character codes)
```

---

## 12. Example: Clean and analyse user data

```python
raw_name = "   rAHUL   pATIL  "
raw_email = "  Rahul.Patil@Example.COM "
raw_phone = "98765-43210"

name = " ".join(raw_name.split()).title()   # removes extra inner spaces too
email = raw_email.strip().lower()
phone = raw_phone.replace("-", "")

username = email.split("@")[0]
domain = email.split("@")[1]
initials = "".join(part[0] for part in name.split())

print(f"Name     : {name}")
print(f"Email    : {email}")
print(f"Username : {username}")
print(f"Domain   : {domain}")
print(f"Phone    : {phone} (valid: {phone.isdigit() and len(phone) == 10})")
print(f"Initials : {initials}")
print(f"Masked   : {'*' * 6 + phone[-4:]}")
```

**Output:**
```
Name     : Rahul Patil
Email    : rahul.patil@example.com
Username : rahul.patil
Domain   : example.com
Phone    : 9876543210 (valid: True)
Initials : RP
Masked   : ******3210
```

---

## ✅ Summary

- Index from **0**; negative indexes count from the end (`-1` = last).
- Slice with `text[start:stop:step]`; `stop` is **not included**; `[::-1]` reverses.
- Strings are **immutable**: methods return new strings, so save the result.
- Key methods: `upper/lower/title`, `strip`, `replace`, `find/count`, `startswith/endswith`, **`split`** and **`join`**.
- `isdigit()`, `isalpha()` etc. help validate input.

---

## 📝 Practice

1. Print the first 3 and last 3 characters of `"Programming"`. *(Pro, ing)*
2. Reverse the string `"Python"` with slicing. *(nohtyP)*
3. Check if a word is a **palindrome** (same forwards and backwards), e.g. `"madam"`. *(Hint: `word == word[::-1]`)*
4. Count how many words are in `"Learning Python is fun and useful"`. *(6)*
5. Convert `"hello world from python"` to `"Hello World From Python"`.
6. From the email `"neha.gupta@company.in"`, extract the name part and the domain. *(neha.gupta, company.in)*
7. Replace all spaces in `"my file name.txt"` with underscores. *(my_file_name.txt)*

▶️ Run the example: [`examples/05_strings.py`](../examples/05_strings.py)

---

[⬅️ Previous: Input, Output & Type Conversion](04-input-output-and-type-conversion.md) | [🏠 Home](../README.md) | [Next: Conditions ➡️](06-conditions.md)
