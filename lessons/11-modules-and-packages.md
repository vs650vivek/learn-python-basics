# Lesson 11: Modules & Packages

[⬅️ Previous: Functions](10-functions.md) | [🏠 Home](../README.md) | [Next: File Handling ➡️](12-file-handling.md)

---

## 🎯 What you will learn

- What modules and packages are
- Different ways to `import`
- Useful built-in modules: `math`, `random`, `datetime`, `os`, `time`, `statistics`
- Creating and using your **own** module
- The `if __name__ == "__main__":` pattern
- Installing third-party packages with `pip`, and virtual environments

---

## 1. What is a module?

A **module** is simply a **Python file** (`.py`) containing functions, variables and classes that you can reuse in other programs.

A **package** is a **folder of modules**.

Python comes with a huge **Standard Library** ("batteries included"): hundreds of ready-made modules for maths, dates, files, internet, and more. And there are **hundreds of thousands** of free third-party packages on **PyPI** (pypi.org).

---

## 2. Importing modules

| Syntax | How you use it |
|--------|----------------|
| `import math` | `math.sqrt(16)` |
| `import math as m` | `m.sqrt(16)` (shorter alias) |
| `from math import sqrt, pi` | `sqrt(16)`, `pi` (no prefix) |
| `from math import *` | everything without prefix (❌ avoid: unclear where names come from) |

```python
import math
print(math.sqrt(16))     # 4.0

from math import pi
print(pi)                # 3.141592653589793

import datetime as dt
print(dt.date.today())   # today's date, e.g. 2026-12-01
```

> 💡 Put all `import` lines at the **top** of your file.

**Explore a module:**
```python
import math
print(dir(math))        # list everything inside the module
help(math.sqrt)         # show help for one function
```

---

## 3. The `math` module

```python
import math

print(math.sqrt(144))      # 12.0
print(math.pow(2, 5))      # 32.0
print(math.ceil(4.2))      # 5   (round UP)
print(math.floor(4.8))     # 4   (round DOWN)
print(math.factorial(5))   # 120
print(math.pi)             # 3.141592653589793
print(math.gcd(24, 36))    # 12
print(round(math.sin(math.radians(30)), 2))   # 0.5

radius = 7
area = math.pi * radius ** 2
print(f"Area: {area:.2f}")   # Area: 153.94
```

---

## 4. The `random` module

```python
import random

print(random.randint(1, 6))          # random integer 1–6 (like a dice), e.g. 4
print(random.random())               # random float between 0 and 1
print(random.uniform(10, 20))        # random float between 10 and 20

colors = ["red", "green", "blue", "yellow"]
print(random.choice(colors))         # one random item, e.g. 'blue'
print(random.sample(colors, 2))      # 2 different random items
random.shuffle(colors)               # shuffle the list in place
print(colors)
```

> 💡 Use `random.seed(42)` at the start to get the **same** "random" results every run, which is useful for testing.

**Example: generate a random 6-digit OTP**

```python
import random
otp = random.randint(100000, 999999)
print(f"Your OTP is {otp}")
```

> ⚠️ For real passwords and security codes, use the `secrets` module instead: `secrets.randbelow(900000) + 100000`.

---

## 5. The `datetime` module

```python
from datetime import date, datetime, timedelta

today = date.today()
print(today)                      # e.g. 2026-12-01
print(today.year, today.month, today.day)

now = datetime.now()
print(now.strftime("%d-%m-%Y %H:%M"))    # e.g. 01-12-2026 09:41

# Create a specific date
independence_day = date(2026, 8, 15)
print(independence_day.strftime("%A, %d %B %Y"))   # Saturday, 15 August 2026

# Date maths
due = date(2026, 12, 1) + timedelta(days=30)
print(due)                        # 2026-12-31

birthday = date(2000, 8, 15)
age_days = (date(2026, 12, 1) - birthday).days
print(age_days)                   # 9604
print(age_days // 365)            # 26 (approximate age in years)

# Text → date
d = datetime.strptime("25-12-2026", "%d-%m-%Y")
print(d.date())                   # 2026-12-25
```

**Common format codes:**

| Code | Meaning | Example |
|------|---------|---------|
| `%d` | Day (2 digits) | 05 |
| `%m` | Month number | 08 |
| `%Y` | Year (4 digits) | 2026 |
| `%B` / `%b` | Month name / short | August / Aug |
| `%A` / `%a` | Weekday / short | Saturday / Sat |
| `%H:%M:%S` | Hours:minutes:seconds (24-hour) | 18:30:00 |
| `%I:%M %p` | 12-hour time with AM/PM | 06:30 PM |

---

## 6. Other handy built-in modules

```python
import statistics
marks = [78, 92, 85, 64, 92]
print(statistics.mean(marks))      # 82.2
print(statistics.median(marks))    # 85
print(statistics.mode(marks))      # 92

import time
print("Wait...")
time.sleep(1)                      # pause for 1 second
print("Done")

import os
print(os.getcwd())                 # current folder
print(os.listdir("."))             # files in the current folder

import sys
print(sys.version)                 # your Python version
```

| Module | Use it for |
|--------|------------|
| `os`, `pathlib`, `shutil` | Files and folders |
| `csv`, `json` | Reading/writing CSV and JSON files (Lesson 12) |
| `collections` | `Counter`, `defaultdict`, `namedtuple` |
| `itertools` | Combinations, permutations, advanced looping |
| `re` | Regular expressions (pattern matching in text) |
| `urllib`, `http` | Internet requests (most people use the `requests` package) |

---

## 7. Creating your own module

Create a file called **`mytools.py`**:

```python
# mytools.py
"""A few handy helper functions."""

GST_RATE = 0.18

def add_gst(price):
    """Return the price including GST."""
    return round(price * (1 + GST_RATE), 2)

def format_inr(amount):
    """Format a number as rupees with 2 decimals."""
    return f"₹{amount:,.2f}"
```

In **another file in the same folder**, for example `main.py`:

```python
# main.py
import mytools

price = 2500
final = mytools.add_gst(price)
print(mytools.format_inr(final))     # ₹2,950.00
print(mytools.GST_RATE)              # 0.18
```

Or: `from mytools import add_gst, format_inr`.

### The `if __name__ == "__main__":` pattern

When Python **runs** a file directly, the special variable `__name__` is `"__main__"`. When the file is **imported**, `__name__` is the module's name.

```python
# mytools.py
def add_gst(price):
    return round(price * 1.18, 2)

if __name__ == "__main__":
    # This runs only when you execute: python mytools.py
    # It does NOT run when another file imports mytools.
    print("Testing add_gst:", add_gst(100))
```

This lets a file be both a **reusable module** and a **runnable script**.

### Packages (folders of modules)

```
my_project/
├── main.py
└── utils/
    ├── __init__.py      ← marks the folder as a package (can be empty)
    ├── money.py
    └── text.py
```

```python
from utils.money import add_gst
from utils import text
```

---

## 8. Installing packages with `pip`

`pip` is Python's package installer. Run these commands in your **terminal** (not inside Python):

```bash
pip install requests          # install a package
pip install pandas openpyxl   # install several
pip list                      # show installed packages
pip show pandas               # details about one package
pip install --upgrade pandas  # upgrade
pip uninstall requests        # remove
```

*(On macOS/Linux use `pip3`, or `python3 -m pip install ...`.)*

**Popular packages to explore later:**

| Package | What it does |
|---------|--------------|
| `requests` | Download web pages and call APIs |
| `pandas` | Data analysis with tables (like Excel in Python) |
| `openpyxl` | Read and write Excel files |
| `matplotlib` | Charts and graphs |
| `numpy` | Fast maths with arrays |
| `flask` / `fastapi` | Build web apps and APIs |
| `beautifulsoup4` | Web scraping |

### Virtual environments (good practice)

A **virtual environment** keeps each project's packages separate, so projects don't conflict.

```bash
python -m venv .venv              # create (once per project)

.venv\Scripts\activate            # activate on Windows
source .venv/bin/activate         # activate on macOS/Linux

pip install requests              # now installs only into this project
pip freeze > requirements.txt     # save the list of packages
pip install -r requirements.txt   # install them on another computer
deactivate                        # leave the environment
```

---

## 9. Example: Dice game with `random`

```python
import random

def roll_dice():
    return random.randint(1, 6)

player = roll_dice()
computer = roll_dice()
print(f"You rolled {player}, computer rolled {computer}.")

if player > computer:
    print("You win! 🎉")
elif player < computer:
    print("Computer wins! 🤖")
else:
    print("It's a tie!")
```

**Possible output:**
```
You rolled 5, computer rolled 3.
You win! 🎉
```

---

## ✅ Summary

- A **module** is a `.py` file; a **package** is a folder of modules.
- `import module`, `import module as alias`, `from module import name`.
- Built-in favourites: `math`, `random`, `datetime`, `statistics`, `os`, `time`.
- Create your own module by saving functions in a `.py` file and importing it.
- `if __name__ == "__main__":` holds code that should run only when the file is executed directly.
- Install extra packages with `pip`; use a **virtual environment** per project.

---

## 📝 Practice

1. Use `math` to calculate the hypotenuse of a right triangle with sides 3 and 4. *(5.0, Hint: `math.sqrt(3**2 + 4**2)` or `math.hypot(3, 4)`)*
2. Simulate tossing a coin 10 times with `random.choice(["Heads", "Tails"])` and count the heads.
3. Print today's date in the format `Tuesday, 01 December 2026`.
4. Calculate how many days are left until **31 December** of this year.
5. Create a module `geometry.py` with functions `circle_area(r)` and `rectangle_area(l, w)`, and use it from another file.
6. Generate a random password of 8 characters using `random.choice()` on a string of letters and digits.

▶️ Run the example: [`examples/11_modules.py`](../examples/11_modules.py)

---

[⬅️ Previous: Functions](10-functions.md) | [🏠 Home](../README.md) | [Next: File Handling ➡️](12-file-handling.md)
