# 📝 Python Practice Exercises

[🏠 Home](../README.md) | ✅ Solutions: [Part 1](solutions/part1_basics.py) · [Part 2](solutions/part2_collections.py) · [Part 3](solutions/part3_functions_files_oop.py)

30 exercises from easy to challenging. **Try each one yourself before looking at the solution!**
If you get stuck: re-read the lesson, print your variables to see what is happening, and break the problem into smaller steps.

**Levels:** 🟢 Easy · 🟡 Medium · 🔴 Challenging

**Run the solutions:**
```bash
python exercises/solutions/part1_basics.py
```

---

## Part 1: Basics (Lessons 02–07)

### 1. 🟢 Swap two numbers
Given `a = 15` and `b = 40`, swap their values (without using a third variable) and print them.
**Expected:** `a = 40, b = 15`

### 2. 🟢 Rectangle calculator
For a rectangle of length `12.5` and width `8`, print the area and perimeter.
**Expected:** `Area = 100.0, Perimeter = 41.0`

### 3. 🟢 Temperature table
Print a Celsius → Fahrenheit table from 0 °C to 100 °C in steps of 20. (`F = C × 9/5 + 32`)
**Expected:**
```
  0°C = 32.0°F
 20°C = 68.0°F
 40°C = 104.0°F
 60°C = 140.0°F
 80°C = 176.0°F
100°C = 212.0°F
```

### 4. 🟢 Even or odd
Write code that prints whether each number in `7, 10, 0, -3` is even or odd.
**Expected:** `7 is odd`, `10 is even`, `0 is even`, `-3 is odd`

### 5. 🟢 Largest of three
Find the largest of three numbers using `if`/`elif`/`else` (not `max()`). Test with `(12, 45, 27)`.
**Expected:** `45`

### 6. 🟡 Grade calculator
Convert marks to a grade: 90+ → A+, 75–89 → A, 60–74 → B, 35–59 → C, below 35 → F. Test with `95, 75, 61, 35, 12`.
**Expected:** `A+ A B C F`

### 7. 🟡 Sum of digits
Find the sum of the digits of `98765` using a `while` loop with `%` and `//`.
**Expected:** `35`

### 8. 🟡 Multiplication table
Print the multiplication table of `12` from 1 to 10 in the format `12 x 1 = 12`.

### 9. 🟡 Character counter
For the sentence `"Python 3 was released in 2008!"`, count the vowels, consonants, digits and spaces.
**Expected:** `Vowels: 7, Consonants: 12, Digits: 5, Spaces: 5`

### 10. 🟡 Palindrome sentence
Check whether a sentence is a palindrome, ignoring spaces and case. Test with `"Never odd or even"` and `"Python is fun"`.
**Expected:** `True`, `False`

---

## Part 2: Lists, Tuples, Dictionaries & Sets (Lessons 08–09)

### 11. 🟢 List statistics
For `marks = [56, 78, 91, 45, 83, 67, 72]`, print the average (2 decimals), highest and lowest.
**Expected:** `Average: 70.29, Highest: 91, Lowest: 45`

### 12. 🟢 Remove duplicates
Remove duplicates from `[3, 1, 3, 2, 1, 5, 2, 4]` while **keeping the original order**.
**Expected:** `[3, 1, 2, 5, 4]`

### 13. 🟡 Second largest
Find the second largest **distinct** number in `[45, 12, 78, 34, 78, 56]`.
**Expected:** `56`

### 14. 🟡 Word frequency
Count how often each word appears in `"to be or not to be that is the question"` and print the words that appear more than once.
**Expected:** `{'to': 2, 'be': 2}`

### 15. 🟡 Merge sales
Merge two dictionaries of monthly sales, adding values for the same key:
`jan = {"pen": 120, "book": 40, "bag": 5}` and `feb = {"pen": 80, "bag": 9, "ruler": 30}`.
**Expected:** `{'pen': 200, 'book': 40, 'bag': 14, 'ruler': 30}`

### 16. 🟡 Class report
Given `scores = {"Aarav": 78, "Diya": 92, "Kabir": 85, "Isha": 64, "Rohan": 71}`, print the topper, the class average, and the students above average.
**Expected:** `Topper: Diya (92)`, `Average: 78.0`, `Above average: ['Diya', 'Kabir']`

### 17. 🟡 Common and different
Using sets, find the elements common to both lists and the elements in only one of them:
`a = [1, 2, 3, 4, 5, 6]`, `b = [4, 5, 6, 7, 8]`.
**Expected:** `Common: [4, 5, 6]`, `Only in one: [1, 2, 3, 7, 8]`

### 18. 🟡 Squares of odd numbers
Using a list comprehension, create a list of the squares of all **odd** numbers from 1 to 15.
**Expected:** `[1, 9, 25, 49, 81, 121, 169, 225]`

### 19. 🔴 Invert a dictionary
Turn `{"Aarav": "A", "Diya": "A+", "Kabir": "A", "Isha": "B"}` (student → grade) into grade → list of students.
**Expected:** `{'A': ['Aarav', 'Kabir'], 'A+': ['Diya'], 'B': ['Isha']}`

### 20. 🔴 Group by first letter
Group `["apple", "avocado", "banana", "blueberry", "cherry", "apricot"]` by first letter.
**Expected:** `{'a': ['apple', 'avocado', 'apricot'], 'b': ['banana', 'blueberry'], 'c': ['cherry']}`

---

## Part 3: Functions, Files, Errors & OOP (Lessons 10–14)

### 21. 🟢 Prime checker
Write `is_prime(n)` that returns `True` or `False`. Use it to count the primes from 1 to 100.
**Expected:** `25 primes`

### 22. 🟢 Factorial two ways
Write `factorial_loop(n)` using a loop and `factorial_recursive(n)` using recursion. Test with 7.
**Expected:** `5040 5040`

### 23. 🟡 Fibonacci list
Write `fibonacci(n)` that returns a list of the first `n` Fibonacci numbers.
**Expected:** `fibonacci(10)` → `[0, 1, 1, 2, 3, 5, 8, 13, 21, 34]`

### 24. 🟡 Password strength
Write `password_strength(pw)` that returns `"Strong"` if the password has at least 8 characters, an uppercase letter, a lowercase letter, a digit and a special character (not a letter or digit); `"Medium"` if it has at least 8 characters and meets 2 or 3 of the other 4 rules; otherwise `"Weak"`.
**Expected:** `"abc"` → Weak, `"password123"` → Medium, `"Pa$$w0rd2026"` → Strong

### 25. 🟡 Safe conversion
Write `to_number(text, default=0)` that converts text to a `float`, returning `default` if the conversion fails (use `try`/`except`).
**Expected:** `to_number("12.5")` → `12.5`, `to_number("abc")` → `0`, `to_number("", None)` → `None`

### 26. 🟡 Stock value from a CSV
Write a list of products `(name, price, quantity)` to `products.csv`, then read it back with `csv.DictReader` and print the total stock value.
Use: Laptop 55000 × 3, Mouse 600 × 25, Monitor 12000 × 4.
**Expected:** `Total stock value: ₹228,000`

### 27. 🟡 File statistics
Write `file_stats(path)` that returns the number of lines, words and characters in a text file. If the file doesn't exist, return `None` and print a friendly message.

### 28. 🔴 Shopping cart class
Create a `ShoppingCart` class with methods `add_item(name, price, qty=1)`, `remove_item(name)`, `subtotal()`, and `total(gst_rate=0.18)`.
Add: Notebook ₹60 × 5, Pen ₹15 × 10, Bag ₹850 × 1, then remove Pen.
**Expected:** `Subtotal: ₹1,150.00`, `Total with 18% GST: ₹1,357.00`

### 29. 🔴 Student and Classroom classes
Create a `Student` class (name, list of marks) with `average()` and `grade()` methods, and a `Classroom` class that stores students and has `topper()` and `class_average()` methods.
Use: Aarav [40, 35, 79, 71, 41], Meera [49, 80, 90, 89, 55], Sara [77, 61, 86, 64, 82].
**Expected:** `Topper: Sara (74.0)`, `Class average: 66.6`

### 30. 🔴 Inventory saved to JSON
Write functions `load_inventory(path)` (returns `{}` if the file doesn't exist), `save_inventory(path, inventory)`, and `update_stock(inventory, item, change)` (raises `ValueError` if stock would go below zero). Start empty, add `apple: 50`, `mango: 20`, sell 15 apples, save, reload, and print the inventory. Then try to sell 100 mangoes and print the error.
**Expected:** `{'apple': 35, 'mango': 20}` and `Error: Not enough mango: only 20 left`

---

## 🏁 Next step: Mini Projects

Ready for something bigger? Build (or study) the [Mini Projects](../projects/): a number guessing game, a calculator, a to-do list that saves to a file, and a student report card generator.

[🏠 Home](../README.md)
