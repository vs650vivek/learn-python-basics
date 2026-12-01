# Lesson 01: Introduction & Setup

[🏠 Home](../README.md) | [Next: Variables & Data Types ➡️](02-variables-and-data-types.md)

---

## 🎯 What you will learn

- What Python is and why it is so popular
- How to install Python on Windows, macOS and Linux
- Two ways to run Python: the **interactive shell** and **script files**
- How to set up **VS Code** (a free code editor)
- Write and run your first program
- Comments, indentation, and how to read error messages

---

## 1. What is Python?

**Python** is a programming language: a way to give instructions to a computer. It was created by **Guido van Rossum** and first released in **1991**.

Python is famous for being **easy to read**. Compare printing "Hello" 5 times:

**Python**
```python
for i in range(5):
    print("Hello")
```

**Java**
```java
public class Main {
    public static void main(String[] args) {
        for (int i = 0; i < 5; i++) {
            System.out.println("Hello");
        }
    }
}
```

Python reads almost like English!

### What can you do with Python?

| Area | Examples |
|------|----------|
| **Data analysis** | Clean and analyse Excel/CSV data, make charts (pandas, matplotlib) |
| **Automation** | Rename 1,000 files, send emails, fill spreadsheets automatically |
| **Web development** | Websites and APIs (Django, Flask, FastAPI) |
| **AI & Machine Learning** | Chatbots, image recognition, predictions (scikit-learn, PyTorch) |
| **Web scraping** | Collect data from websites |
| **Games & apps** | Simple games (pygame), desktop apps |
| **Testing** | Automated software testing (pytest, Selenium) |

---

## 2. Installing Python

### Windows

1. Go to **[python.org/downloads](https://www.python.org/downloads/)** and click the yellow **Download Python 3.x** button.
2. Run the installer.
3. ⚠️ **IMPORTANT:** tick the box **"Add python.exe to PATH"** at the bottom of the first screen.
4. Click **Install Now** and wait until it finishes.
5. Check it worked: open **Command Prompt** (press `Win`, type `cmd`, press `Enter`) and type:
   ```
   python --version
   ```
   You should see something like `Python 3.13.1`. Any version **3.10 or newer** is fine for this course.

### macOS

1. Download the macOS installer from [python.org/downloads](https://www.python.org/downloads/) and run it.
2. Open **Terminal** and type:
   ```
   python3 --version
   ```
   On a Mac, use `python3` (and `pip3`) instead of `python`.

### Linux

Python 3 is usually already installed. Check with `python3 --version`. If not:
```
sudo apt install python3 python3-pip      # Ubuntu / Debian
```

### No installation? Try online

You can practise in the browser with **Google Colab** (colab.research.google.com), **Replit**, or **python.org/shell**.

---

## 3. Running Python: two ways

### Way 1: The interactive shell (REPL)

Type `python` (or `python3`) in the terminal and press `Enter`. You see `>>>`. Type code and get the answer immediately:

```python
>>> 2 + 3
5
>>> print("Namaste!")
Namaste!
>>> 10 * 365
3650
```

Type `exit()` (or press `Ctrl + Z` then `Enter` on Windows, `Ctrl + D` on Mac/Linux) to leave.

👉 The shell is great for **quick experiments**.

### Way 2: Script files (`.py`)

For real programs, write code in a file ending with `.py` and run the whole file.

1. Create a file named `hello.py`.
2. Write:
   ```python
   print("Hello, World!")
   ```
3. Open a terminal **in the same folder** and run:
   ```
   python hello.py
   ```
   **Output:**
   ```
   Hello, World!
   ```

---

## 4. Setting up VS Code (recommended editor)

**Visual Studio Code** is a free, popular editor.

1. Download it from **[code.visualstudio.com](https://code.visualstudio.com/)** and install it.
2. Open VS Code → click the **Extensions** icon on the left (or `Ctrl + Shift + X`).
3. Search **"Python"** and install the extension by **Microsoft**.
4. **File → Open Folder** → create/choose a folder like `python-practice`.
5. Create a new file `hello.py`, type your code, and press the **▶ Run** button (top-right), or right-click → **Run Python File in Terminal**.

Other good options: **PyCharm Community** (free), **Thonny** (very simple, made for beginners), **Jupyter Notebook**.

---

## 5. Your first real program

Create `first_program.py`:

```python
# My first Python program
print("Hello, World!")
print("My name is Vivek.")
print("I am learning Python.")
print(2026 - 2000)
```

**Output:**
```
Hello, World!
My name is Vivek.
I am learning Python.
26
```

**What's happening:**
- `print()` is a **function** that shows something on the screen.
- Text must be inside quotes: `"Hello"` or `'Hello'`. Text is called a **string**.
- Numbers don't need quotes, and Python can calculate them: `2026 - 2000` → `26`.
- Python runs the lines **from top to bottom**, one at a time.

---

## 6. Comments

**Comments** are notes for humans. Python ignores them.

```python
# This is a single-line comment
print("Hello")  # A comment can also go at the end of a line

"""
This is a multi-line string.
It is often used as a multi-line comment
or to describe what a file or function does.
"""
```

Use comments to explain **why** you did something, not to repeat what the code obviously does.

---

## 7. Indentation matters!

Python uses **indentation** (spaces at the start of a line) to group code. Other languages use `{ }`.

```python
age = 20
if age >= 18:
    print("You can vote.")       # indented: belongs to the if
    print("Don't forget your ID.")
print("This line always runs.")  # not indented: outside the if
```

- Use **4 spaces** for each level (VS Code does this automatically when you press `Tab`).
- Wrong indentation causes an `IndentationError`.

---

## 8. Reading error messages

Errors are normal. Let's make one on purpose:

```python
print("Hello"
```

**Output:**
```
  File "hello.py", line 1
    print("Hello"
         ^
SyntaxError: '(' was never closed
```

**How to read it:**
1. Look at the **last line** first: the **type** of error (`SyntaxError`) and a description.
2. Look at the **line number** (`line 1`).
3. The `^` arrow points near the problem.

**Common beginner errors:**

| Error | Example | Cause |
|-------|---------|-------|
| `SyntaxError` | `print("Hi"` | Missing bracket, quote or colon |
| `NameError` | `prnt("Hi")` | Misspelt name, or using a variable before creating it |
| `IndentationError` | wrong spaces | Inconsistent or missing indentation |
| `TypeError` | `"Age: " + 25` | Mixing types that can't be combined |

We will learn to handle errors properly in Lesson 13.

---

## 9. Python is case-sensitive

`print`, `Print` and `PRINT` are **different**:

```python
print("ok")   # works
Print("ok")   # NameError: name 'Print' is not defined
```

---

## ✅ Summary

- Python is an easy-to-read language used for data, automation, web, AI and much more.
- Install it from python.org and **tick "Add to PATH"** on Windows.
- Use the **shell** (`>>>`) for quick tests and **`.py` files** for programs: `python file.py`.
- `print()` shows output; `#` starts a comment.
- Indentation (4 spaces) is part of the syntax. Python is case-sensitive.
- Read error messages from the **last line** up.

---

## 📝 Practice

1. Install Python and check the version in your terminal.
2. Open the Python shell and calculate: `365 * 24` (hours in a year) and `100 / 3`.
3. Write a program `about_me.py` that prints your name, your city and your favourite food on 3 lines.
4. Print the result of `2 ** 10`. What do you think `**` does? *(Power: 2¹⁰ = 1024)*
5. Make a mistake on purpose (remove a quote) and read the error message.

▶️ Run the example: [`examples/01_hello_world.py`](../examples/01_hello_world.py)

---

[🏠 Home](../README.md) | [Next: Variables & Data Types ➡️](02-variables-and-data-types.md)
