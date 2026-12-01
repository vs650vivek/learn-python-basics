"""Solutions: Part 2, Lists, Tuples, Dictionaries & Sets (exercises 11–20).

Run:  python exercises/solutions/part2_collections.py
"""

print("=== Exercise 11: List statistics ===")
marks = [56, 78, 91, 45, 83, 67, 72]
print(f"Average: {sum(marks) / len(marks):.2f}, Highest: {max(marks)}, Lowest: {min(marks)}")

print("\n=== Exercise 12: Remove duplicates (keep order) ===")
numbers = [3, 1, 3, 2, 1, 5, 2, 4]
unique = []
for n in numbers:
    if n not in unique:
        unique.append(n)
print(unique)
# A shorter trick: list(dict.fromkeys(numbers))

print("\n=== Exercise 13: Second largest ===")
values = [45, 12, 78, 34, 78, 56]
distinct = sorted(set(values), reverse=True)
print(distinct[1])

print("\n=== Exercise 14: Word frequency ===")
text = "to be or not to be that is the question"
freq = {}
for word in text.split():
    freq[word] = freq.get(word, 0) + 1
repeated = {w: c for w, c in freq.items() if c > 1}
print(repeated)

print("\n=== Exercise 15: Merge sales ===")
jan = {"pen": 120, "book": 40, "bag": 5}
feb = {"pen": 80, "bag": 9, "ruler": 30}
merged = jan.copy()
for item, qty in feb.items():
    merged[item] = merged.get(item, 0) + qty
print(merged)

print("\n=== Exercise 16: Class report ===")
scores = {"Aarav": 78, "Diya": 92, "Kabir": 85, "Isha": 64, "Rohan": 71}
topper = max(scores, key=scores.get)
average = sum(scores.values()) / len(scores)
above = [name for name, s in scores.items() if s > average]
print(f"Topper: {topper} ({scores[topper]})")
print(f"Average: {average}")
print(f"Above average: {above}")

print("\n=== Exercise 17: Common and different ===")
a = [1, 2, 3, 4, 5, 6]
b = [4, 5, 6, 7, 8]
print("Common:", sorted(set(a) & set(b)))
print("Only in one:", sorted(set(a) ^ set(b)))

print("\n=== Exercise 18: Squares of odd numbers ===")
print([n ** 2 for n in range(1, 16) if n % 2 == 1])

print("\n=== Exercise 19: Invert a dictionary ===")
grades = {"Aarav": "A", "Diya": "A+", "Kabir": "A", "Isha": "B"}
by_grade = {}
for student, grade in grades.items():
    by_grade.setdefault(grade, []).append(student)
print(by_grade)

print("\n=== Exercise 20: Group by first letter ===")
fruits = ["apple", "avocado", "banana", "blueberry", "cherry", "apricot"]
groups = {}
for fruit in fruits:
    first = fruit[0]
    if first not in groups:
        groups[first] = []
    groups[first].append(fruit)
print(groups)
