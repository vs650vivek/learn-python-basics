"""Lesson 09: Dictionaries & sets."""

student = {"name": "Diya Singh", "roll_no": 102, "class": "10-B"}
print(student["name"], student.get("age", "Unknown"), "class" in student)

student["age"] = 15
student["class"] = "11-A"
student.update({"city": "Delhi"})
del student["roll_no"]
print(student)

prices = {"apple": 120, "mango": 80, "banana": 40}
for fruit, price in prices.items():
    print(f"{fruit:<8} ₹{price}/kg")
print("Most expensive:", max(prices, key=prices.get))

# list of dictionaries
employees = [
    {"id": "E101", "name": "Anil Mehra", "dept": "Sales", "salary": 48000},
    {"id": "E103", "name": "Chetan Bhave", "dept": "IT", "salary": 71000},
    {"id": "E105", "name": "Esha Goel", "dept": "IT", "salary": 80000},
    {"id": "E107", "name": "Gauri Kulkarni", "dept": "Marketing", "salary": 37000},
]
print("IT team:", [e["name"] for e in employees if e["dept"] == "IT"])
print("Total salary:", sum(e["salary"] for e in employees))
print("Top earner:", max(employees, key=lambda e: e["salary"])["name"])

# counting words
counts = {}
for word in "the cat and the dog and the bird".split():
    counts[word] = counts.get(word, 0) + 1
print(counts)

# grouping
sales = [("North", 15000), ("South", 7500), ("North", 33000), ("East", 4000), ("South", 12000)]
by_region = {}
for region, amount in sales:
    by_region[region] = by_region.get(region, 0) + amount
print(by_region)

# dictionary comprehension
print({n: n ** 2 for n in range(1, 6)})
print(dict(zip(["Aarav", "Diya", "Kabir"], [78, 92, 85])))

# sets
print(set([1, 2, 2, 3, 3, 3, 4]))
python_students = {"Aarav", "Diya", "Kabir", "Isha"}
excel_students = {"Diya", "Isha", "Rohan", "Meera"}
print("Both:", sorted(python_students & excel_students))
print("Either:", sorted(python_students | excel_students))
print("Only Python:", sorted(python_students - excel_students))
