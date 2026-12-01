"""Lesson 06: Conditions (if / elif / else)."""

temperature = 38
if temperature > 35:
    print("It's very hot today! Drink plenty of water.")

age = 16
if age >= 18:
    print("You can vote.")
else:
    print(f"You cannot vote yet. Wait {18 - age} more years.")

# grade with elif
for marks in [95, 82, 64, 40, 20]:
    if marks >= 90:
        grade = "A+"
    elif marks >= 75:
        grade = "A"
    elif marks >= 60:
        grade = "B"
    elif marks >= 35:
        grade = "C"
    else:
        grade = "F"
    print(f"Marks: {marks:3}  Grade: {grade}")

# combining conditions
day = "Sunday"
if day in ("Saturday", "Sunday"):
    print("Weekend! 🎉")

# one-line condition
print("Adult" if age >= 18 else "Minor")

# electricity bill
units = 250
if units <= 100:
    bill = units * 3
elif units <= 200:
    bill = 100 * 3 + (units - 100) * 5
else:
    bill = 100 * 3 + 100 * 5 + (units - 200) * 7
print(f"Units: {units}, energy charge: ₹{bill}, total with ₹50 fixed charge: ₹{bill + 50}")

# leap years
for year in [2026, 2028, 1900, 2000]:
    leap = (year % 4 == 0 and year % 100 != 0) or year % 400 == 0
    print(year, "is a leap year" if leap else "is not a leap year")

# match statement (Python 3.10+)
for command in ["start", "stop", "wait", "dance"]:
    match command:
        case "start":
            print("Starting the engine...")
        case "stop":
            print("Stopping the engine.")
        case "pause" | "wait":
            print("Pausing.")
        case _:
            print(f"Unknown command: {command}")
