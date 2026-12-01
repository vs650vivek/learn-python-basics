"""Solutions: Part 1, Basics (exercises 1–10).

Run:  python exercises/solutions/part1_basics.py
There is usually more than one correct solution. If yours gives the same output, it's correct!
"""

print("=== Exercise 1: Swap two numbers ===")
a, b = 15, 40
a, b = b, a
print(f"a = {a}, b = {b}")

print("\n=== Exercise 2: Rectangle calculator ===")
length, width = 12.5, 8
print(f"Area = {length * width}, Perimeter = {2 * (length + width)}")

print("\n=== Exercise 3: Temperature table ===")
for c in range(0, 101, 20):
    f = c * 9 / 5 + 32
    print(f"{c:>3}°C = {f}°F")

print("\n=== Exercise 4: Even or odd ===")
for n in [7, 10, 0, -3]:
    print(f"{n} is {'even' if n % 2 == 0 else 'odd'}")

print("\n=== Exercise 5: Largest of three ===")
x, y, z = 12, 45, 27
if x >= y and x >= z:
    largest = x
elif y >= z:
    largest = y
else:
    largest = z
print(largest)

print("\n=== Exercise 6: Grade calculator ===")
grades = []
for marks in [95, 75, 61, 35, 12]:
    if marks >= 90:
        grades.append("A+")
    elif marks >= 75:
        grades.append("A")
    elif marks >= 60:
        grades.append("B")
    elif marks >= 35:
        grades.append("C")
    else:
        grades.append("F")
print(" ".join(grades))

print("\n=== Exercise 7: Sum of digits ===")
number = 98765
total = 0
while number > 0:
    total += number % 10    # take the last digit
    number //= 10           # remove the last digit
print(total)

print("\n=== Exercise 8: Multiplication table ===")
n = 12
for i in range(1, 11):
    print(f"{n} x {i} = {n * i}")

print("\n=== Exercise 9: Character counter ===")
sentence = "Python 3 was released in 2008!"
vowels = consonants = digits = spaces = 0
for ch in sentence.lower():
    if ch in "aeiou":
        vowels += 1
    elif ch.isalpha():
        consonants += 1
    elif ch.isdigit():
        digits += 1
    elif ch == " ":
        spaces += 1
print(f"Vowels: {vowels}, Consonants: {consonants}, Digits: {digits}, Spaces: {spaces}")

print("\n=== Exercise 10: Palindrome sentence ===")
for text in ["Never odd or even", "Python is fun"]:
    cleaned = text.replace(" ", "").lower()
    print(cleaned == cleaned[::-1])
