# Lesson 12: File Handling

[⬅️ Previous: Modules & Packages](11-modules-and-packages.md) | [🏠 Home](../README.md) | [Next: Error Handling ➡️](13-error-handling.md)

---

## 🎯 What you will learn

- Why programs need files
- Opening files with `open()` and the `with` statement
- File modes: read `r`, write `w`, append `a`
- Reading a whole file, line by line, or into a list
- Writing and appending text
- Working with **CSV** files (`csv` module)
- Working with **JSON** files (`json` module)
- Handling paths and folders with `pathlib`

---

## 1. Why files?

Variables disappear when your program ends. **Files** let you **save data permanently** and **read data** created by other programs (like Excel exports, logs, or reports).

---

## 2. Opening a file: `open()` and `with`

```python
with open("notes.txt", "w", encoding="utf-8") as file:
    file.write("Hello, file!\n")
```

- `open(filename, mode)` opens a file and returns a file object.
- **`with`** automatically **closes** the file when the block ends, even if an error happens. ✅ Always use `with`.
- `encoding="utf-8"` makes sure special characters (₹, é, Hindi text, emojis) are saved correctly. It's a good habit to always include it.

### File modes

| Mode | Name | What it does | If the file doesn't exist |
|------|------|--------------|---------------------------|
| `"r"` | Read (default) | Read the file | ❌ `FileNotFoundError` |
| `"w"` | Write | **Erase** the file and write from scratch | Creates it |
| `"a"` | Append | Add to the **end** of the file | Creates it |
| `"x"` | Create | Create a new file; error if it exists | Creates it |
| `"r+"` | Read + write | Read and write | ❌ Error |
| `"rb"` / `"wb"` | Binary | For images, PDFs, etc. | |

> ⚠️ **`"w"` deletes everything** already in the file. Use `"a"` to add to an existing file.

---

## 3. Writing to a file

```python
with open("shopping.txt", "w", encoding="utf-8") as f:
    f.write("Milk\n")
    f.write("Bread\n")
    f.write("Eggs\n")
```

> `write()` does **not** add a new line automatically: add `\n` yourself.

**Write a list of lines:**

```python
items = ["Rice", "Dal", "Tea"]
with open("shopping.txt", "a", encoding="utf-8") as f:   # append
    for item in items:
        f.write(item + "\n")
```

Now `shopping.txt` contains:
```
Milk
Bread
Eggs
Rice
Dal
Tea
```

You can also use `print()` to write into a file:
```python
with open("log.txt", "a", encoding="utf-8") as f:
    print("Program started", file=f)
```

---

## 4. Reading a file

### Read everything at once: `read()`

```python
with open("shopping.txt", "r", encoding="utf-8") as f:
    content = f.read()
print(content)
```

### Read line by line (best for big files)

```python
with open("shopping.txt", encoding="utf-8") as f:
    for line in f:
        print(line.strip())     # strip() removes the '\n' at the end
```

### Read into a list: `readlines()` or `read().splitlines()`

```python
with open("shopping.txt", encoding="utf-8") as f:
    items = f.read().splitlines()
print(items)         # ['Milk', 'Bread', 'Eggs', 'Rice', 'Dal', 'Tea']
print(len(items))    # 6
```

> 💡 `f.readlines()` keeps the `\n` at the end of each line; `f.read().splitlines()` removes it.

### Example: count lines, words and characters

```python
with open("shopping.txt", encoding="utf-8") as f:
    text = f.read()

print("Lines:", len(text.splitlines()))     # Lines: 6
print("Words:", len(text.split()))          # Words: 6
print("Characters:", len(text))             # Characters: 29 (including the 6 newlines)
```

---

## 5. CSV files

**CSV** (Comma-Separated Values) is a simple text format for tables. Excel and Google Sheets can open and save CSV files.

`students.csv`:
```
name,maths,science,english
Aarav,40,35,79
Diya,59,52,52
Kabir,45,82,51
```

### Writing a CSV file

```python
import csv

rows = [
    ["name", "maths", "science", "english"],
    ["Aarav", 40, 35, 79],
    ["Diya", 59, 52, 52],
    ["Kabir", 45, 82, 51],
]

with open("students.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerows(rows)
```

> 💡 Always use `newline=""` when writing CSV files; otherwise Windows may add blank lines between rows.

### Reading a CSV file with `csv.reader` (rows as lists)

```python
import csv

with open("students.csv", newline="", encoding="utf-8") as f:
    reader = csv.reader(f)
    header = next(reader)          # first row = column names
    for row in reader:
        print(row)
```

**Output:**
```
['Aarav', '40', '35', '79']
['Diya', '59', '52', '52']
['Kabir', '45', '82', '51']
```

> ⚠️ Everything read from a CSV is a **string**. Convert numbers with `int()` or `float()`.

### Reading with `csv.DictReader` (rows as dictionaries) ✅ recommended

```python
import csv

with open("students.csv", newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        total = int(row["maths"]) + int(row["science"]) + int(row["english"])
        print(f"{row['name']}: total = {total}")
```

**Output:**
```
Aarav: total = 154
Diya: total = 163
Kabir: total = 178
```

### Writing with `csv.DictWriter`

```python
import csv

results = [
    {"name": "Aarav", "total": 154, "result": "Pass"},
    {"name": "Diya", "total": 163, "result": "Pass"},
]

with open("results.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["name", "total", "result"])
    writer.writeheader()
    writer.writerows(results)
```

> 💡 For serious data analysis with CSV and Excel files, the `pandas` package is the next step: `pd.read_csv("students.csv")`.

---

## 6. JSON files

**JSON** is a text format for structured data (dictionaries and lists). It's used everywhere: web APIs, config files, saving app data.

```python
import json

settings = {
    "username": "vivek",
    "theme": "dark",
    "font_size": 14,
    "languages": ["Python", "SQL"],
}

# Save to a file
with open("settings.json", "w", encoding="utf-8") as f:
    json.dump(settings, f, indent=4)

# Load from a file
with open("settings.json", encoding="utf-8") as f:
    loaded = json.load(f)

print(loaded["theme"])          # dark
print(loaded["languages"][0])   # Python
```

`settings.json` looks like this:
```json
{
    "username": "vivek",
    "theme": "dark",
    "font_size": 14,
    "languages": [
        "Python",
        "SQL"
    ]
}
```

**Convert to/from JSON text (strings):**
```python
text = json.dumps({"a": 1, "b": [1, 2]})   # dict → string
data = json.loads(text)                     # string → dict
```

| Python | JSON |
|--------|------|
| `dict` | object `{ }` |
| `list`, `tuple` | array `[ ]` |
| `str` | string |
| `int`, `float` | number |
| `True` / `False` | `true` / `false` |
| `None` | `null` |

---

## 7. Paths and folders with `pathlib`

```python
from pathlib import Path

folder = Path("reports")
folder.mkdir(exist_ok=True)              # create a folder (no error if it exists)

file = folder / "summary.txt"            # join paths with /  (works on every OS)
file.write_text("Total sales: 17,42,600\n", encoding="utf-8")
print(file.read_text(encoding="utf-8"))  # Total sales: 17,42,600

print(file.exists())      # True
print(file.name)          # summary.txt
print(file.suffix)        # .txt
print(file.stem)          # summary

# List all .txt files in a folder
for p in folder.glob("*.txt"):
    print(p)
```

**Check before reading:**
```python
from pathlib import Path

if Path("data.csv").exists():
    print("Found it!")
else:
    print("data.csv is missing")
```

---

## 8. Example: Expense tracker that saves to a file

```python
import csv
from pathlib import Path

FILE = Path("expenses.csv")

def add_expense(date, category, amount):
    new_file = not FILE.exists()
    with open(FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        if new_file:
            writer.writerow(["date", "category", "amount"])   # header once
        writer.writerow([date, category, amount])

def summary():
    totals = {}
    with open(FILE, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            amount = float(row["amount"])
            totals[row["category"]] = totals.get(row["category"], 0) + amount
    return totals

add_expense("2026-12-01", "Food", 450)
add_expense("2026-12-01", "Transport", 120)
add_expense("2026-12-02", "Food", 380)
add_expense("2026-12-02", "Bills", 1350)

for category, total in summary().items():
    print(f"{category:<10} ₹{total:,.2f}")
```

**Output (first run):**
```
Food       ₹830.00
Transport  ₹120.00
Bills      ₹1,350.00
```

Run it again and the totals grow, because the data is **saved** in `expenses.csv`!

---

## ⚠️ Common mistakes

| Mistake | Fix |
|---------|-----|
| `FileNotFoundError` | Check the file name and that you are running Python **from the right folder** (`os.getcwd()` shows where you are) |
| Lost data after opening with `"w"` | Use `"a"` to append |
| Blank lines in CSV on Windows | Add `newline=""` to `open()` |
| Doing maths on CSV values | Convert with `int()` / `float()` first |
| Strange characters (₹ shows as `â‚¹`) | Use `encoding="utf-8"` |
| Forgetting to close a file | Use `with open(...)`, which closes automatically |

---

## ✅ Summary

- Use `with open(file, mode, encoding="utf-8") as f:`; it closes the file for you.
- `"r"` read, `"w"` overwrite, `"a"` append.
- Read with `read()`, loop over lines, or `read().splitlines()`.
- `csv.DictReader` / `csv.DictWriter` make CSV files easy; values are read as strings.
- `json.dump` / `json.load` save and load dictionaries and lists.
- `pathlib.Path` handles file paths and folders on any operating system.

---

## 📝 Practice

1. Write 5 of your favourite movies to `movies.txt`, one per line. Then read the file and print them with numbers (1. ..., 2. ...).
2. Append 2 more movies to the same file without deleting the first 5.
3. Write a program that counts how many lines in a text file contain the word "Python".
4. Create a CSV file of 5 products (name, price, quantity). Read it back and print the total value of all stock (price × quantity).
5. Save a dictionary of your contacts (name → phone) to `contacts.json`, then load it and print each contact.
6. Read `students.csv` from this lesson and write a new file `toppers.csv` with only the students whose total is 160 or more. *(Diya and Kabir)*

▶️ Run the example: [`examples/12_file_handling.py`](../examples/12_file_handling.py)

---

[⬅️ Previous: Modules & Packages](11-modules-and-packages.md) | [🏠 Home](../README.md) | [Next: Error Handling ➡️](13-error-handling.md)
