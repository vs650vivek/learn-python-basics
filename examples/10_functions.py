"""Lesson 10: Functions."""


def greet(name="friend"):
    """Print a greeting."""
    print(f"Hello, {name}!")


def add(a, b):
    return a + b


def stats(numbers):
    """Return (minimum, maximum, average)."""
    return min(numbers), max(numbers), sum(numbers) / len(numbers)


def calculate_emi(principal: float, annual_rate: float, years: int) -> float:
    """Return the monthly EMI for a loan."""
    r = annual_rate / 12 / 100
    n = years * 12
    return principal * r * (1 + r) ** n / ((1 + r) ** n - 1)


def total(*numbers):
    return sum(numbers)


def profile(**details):
    for key, value in details.items():
        print(f"  {key}: {value}")


def factorial(n):
    return 1 if n <= 1 else n * factorial(n - 1)


greet()
greet("Priya")
print(add(5, 3), add(add(1, 2), 3))
low, high, avg = stats([45, 82, 30, 67, 91])
print(low, high, avg)
print(f"EMI on ₹5,00,000 at 8.5% for 5 years: ₹{calculate_emi(500000, 8.5, 5):,.2f}")
print(total(10, 20, 30, 40))
profile(name="Asha", city="Chennai", job="Engineer")
print("5! =", factorial(5))

# lambda, sorted, map, filter
students = [("Aarav", 78), ("Diya", 92), ("Kabir", 85)]
print(sorted(students, key=lambda s: s[1], reverse=True))
prices = [100, 250, 80, 400]
print(list(map(lambda p: round(p * 1.18, 2), prices)))
print(list(filter(lambda p: p > 150, prices)))


# grading system built from small functions
def average(marks):
    return sum(marks) / len(marks)


def grade(avg):
    if avg >= 70:
        return "A"
    elif avg >= 60:
        return "B"
    elif avg >= 50:
        return "C"
    return "D"


def has_passed(marks, pass_mark=35):
    return min(marks) >= pass_mark


def report_line(name, marks):
    avg = average(marks)
    result = "Pass" if has_passed(marks) else "Fail"
    return f"{name:<15} Avg: {avg:5.1f}  Grade: {grade(avg)}  {result}"


class_marks = {
    "Aarav Mehta": [40, 35, 79, 71, 41],
    "Meera Pillai": [49, 80, 90, 89, 55],
    "Rohan Iyer": [34, 97, 29, 39, 58],
    "Sara Thomas": [77, 61, 86, 64, 82],
}
for student_name, marks in class_marks.items():
    print(report_line(student_name, marks))
