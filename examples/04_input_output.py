"""Lesson 04: Input, output & type conversion.

This program asks you questions. Type an answer and press Enter.
"""

# ---- print() options ----
print("A", "B", "C", sep="-")          # A-B-C
print("Loading", end="")
print("...Done!")
print("Name\tAge\nRavi\t31")           # tab and new line

# ---- f-strings and number formatting ----
name, age = "Rahul", 28
print(f"My name is {name} and next year I will be {age + 1}.")
print(f"{3.14159:.2f} | {1500000:,} | {0.256:.1%} | {42:05d} | [{'Hi':^10}]")

# ---- A neat table ----
items = [("Notebook", 5, 60), ("Pen", 10, 15), ("School Bag", 1, 850)]
print(f"\n{'Item':<12}{'Qty':>5}{'Price':>8}{'Amount':>10}")
print("-" * 35)
for item, qty, price in items:
    print(f"{item:<12}{qty:>5}{price:>8}{qty * price:>10,}")
print("-" * 35)

# ---- Type conversion ----
print(int("25") + 5, float("3.5"), str(100) + "!", int(9.99), round(9.99))
print(bool(0), bool(""), bool("hi"), bool(5))

# ---- Simple interest calculator (uses input) ----
print("\n=== Simple Interest Calculator ===")
principal = float(input("Enter principal amount (₹): "))
rate = float(input("Enter annual interest rate (%): "))
years = int(input("Enter time (years): "))

interest = principal * rate * years / 100
print(f"\nPrincipal : ₹{principal:,.2f}")
print(f"Interest  : ₹{interest:,.2f}")
print(f"Total     : ₹{principal + interest:,.2f}")
