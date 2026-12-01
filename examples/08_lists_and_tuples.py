"""Lesson 08: Lists & tuples."""

colors = ["red", "green", "blue", "yellow", "purple"]
print(colors[0], colors[-1], colors[1:3])

cart = ["milk"]
cart.append("bread")
cart.insert(0, "eggs")
cart.extend(["rice", "dal"])
print("Cart:", cart)
cart.remove("milk")
last = cart.pop()
print("Removed", last, "->", cart)

marks = [78, 92, 85, 64, 92]
print("len/sum/max/min:", len(marks), sum(marks), max(marks), min(marks))
print("average:", sum(marks) / len(marks), "| count of 92:", marks.count(92))

nums = [5, 2, 9, 1, 7]
print("sorted copy:", sorted(nums), "original:", nums)
nums.sort(reverse=True)
print("sorted in place (desc):", nums)

# copying
a = [1, 2, 3]
b = a.copy()
b.append(4)
print("a:", a, "b:", b)

# list comprehensions
print([n ** 2 for n in range(1, 6)])
print([n for n in [12, 7, 3, 18, 25, 4] if n % 2 == 0])
print(["Pass" if m >= 35 else "Fail" for m in [45, 82, 30, 67]])

# nested lists
students = [["Aarav", 78, 85], ["Diya", 92, 88], ["Kabir", 65, 70]]
for name, maths, science in students:
    print(f"{name:<6} total = {maths + science}")

# tuples and unpacking
person = ("Neha", 28, "Delhi")
name, age, city = person
print(name, age, city)
first, *rest = [1, 2, 3, 4]
print(first, rest)

# marks analysis
names = ["Aarav", "Diya", "Kabir", "Isha", "Rohan", "Meera"]
scores = [53, 69, 66, 64, 51, 73]
avg = sum(scores) / len(scores)
print(f"Class average: {avg:.2f}")
print("Above average:", ", ".join(n for n, s in zip(names, scores) if s > avg))
for rank, (score, n) in enumerate(sorted(zip(scores, names), reverse=True), start=1):
    print(f"{rank}. {n:<6} {score}")
