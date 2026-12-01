# 🛠️ Mini Projects

[🏠 Home](../README.md)

Small, complete programs that combine everything from the lessons. For each project:

1. **Run it** and play with it.
2. **Read the code** top to bottom. Every function does one small job.
3. **Try the challenges** to extend it in your own way.

```bash
python projects/number_guessing_game.py
```

---

## 1. 🎯 [Number Guessing Game](number_guessing_game.py)

The computer picks a secret number; you get hints ("Too high" / "Too low") until you find it or run out of attempts. Three difficulty levels and a running score.

**Concepts:** `random`, `while` / `for` loops, `if` / `elif`, input validation with `try` / `except`, functions, dictionaries.

**Challenges:**
- Save the best score (fewest attempts) to a file.
- Add a "hint" option that tells whether the number is even or odd.
- Let the *computer* guess a number that *you* choose (binary search!).

---

## 2. 🧮 [Simple Calculator](simple_calculator.py)

A menu-driven calculator with add, subtract, multiply, divide, power and percentage, plus a history of calculations.

**Concepts:** functions, a dictionary that maps menu options to functions, loops, error handling (`ZeroDivisionError`, `ValueError`).

**Challenges:**
- Add square root and remainder (`%`) operations.
- Save the history to a text file when the user quits.
- Allow the user to use the previous result as the first number.

---

## 3. 📝 [To-Do List](todo_list.py)

Add, complete, delete and list tasks. Tasks are saved in `todo.json`, so they're still there next time.

**Concepts:** lists of dictionaries, JSON files, `pathlib`, `datetime`, menus, functions.

**Challenges:**
- Add a priority (High/Medium/Low) and sort tasks by priority.
- Add a due date and highlight overdue tasks.
- Add a search option.

---

## 4. 🏫 [Student Report Card](student_report_card.py)

Reads marks from [`data/students.csv`](data/students.csv) (15 students, 5 subjects), calculates totals, averages, grades, pass/fail and ranks, prints a formatted report with a summary, and saves `report_card.csv`.

**Concepts:** CSV reading/writing, dictionaries, list sorting with `key=`, functions, f-string alignment, sets.

**Sample output (first lines):**
```
Rank Roll  Name             Class  Total   Avg  Grade Result
------------------------------------------------------------
1    108   Sara Thomas      10-B     370  74.0  A     Pass
2    106   Meera Pillai     10-B     363  72.6  A     Pass
3    109   Vikram Chauhan   10-A     353  70.6  A     Pass
4    111   Karan Malhotra   10-A     345  69.0  B     Fail (Science)
```

**Challenges:**
- Give each student a personal report file (`reports/Sara_Thomas.txt`).
- Add a menu to search for a student by name or roll number.
- Use the `openpyxl` package to save the report as an Excel file.

---

[🏠 Home](../README.md)
