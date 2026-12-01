"""Lesson 02: Variables & data types."""

# ---- Variables ----
name = "Priya"
age = 25
print(name, "is", age, "years old")

score = 10
score = score + 5          # update a variable
print("Score:", score)     # 15

# ---- Data types ----
print(type(25))            # <class 'int'>
print(type(3.14))          # <class 'float'>
print(type("Hello"))       # <class 'str'>
print(type(True))          # <class 'bool'>
print(type(None))          # <class 'NoneType'>
print(type("25"))          # <class 'str'>  (quotes make it text)

# ---- Numbers ----
population = 1_400_000_000           # underscores for readability
print(population)
print(10 / 4, 10 / 2)                # 2.5 5.0  (division gives a float)
print(0.1 + 0.2, round(0.1 + 0.2, 2))

# ---- Strings ----
first, last = "Amit", "Sharma"
full = first + " " + last
print(full, "| length:", len(full))
print("-" * 20)

# ---- Booleans and None ----
is_student = True
print(10 > 5, 10 == 5)
middle_name = None
print(middle_name is None)

# ---- Multiple assignment and swapping ----
x, y = 10, 20
x, y = y, x
print("After swap:", x, y)           # 20 10

# ---- Example: student profile ----
SCHOOL = "Green Valley School"       # constant (UPPER_CASE)
student_name = "Kavya Menon"
roll_number = 114
percentage = 61.0
print("School:", SCHOOL)
print("Name:", student_name)
print("Roll No:", roll_number)
print("Percentage:", percentage, type(percentage))
