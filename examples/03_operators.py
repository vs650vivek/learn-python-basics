"""Lesson 03: Operators."""

a, b = 17, 5
print("a + b =", a + b)      # 22
print("a - b =", a - b)      # 12
print("a * b =", a * b)      # 85
print("a / b =", a / b)      # 3.4
print("a // b =", a // b)    # 3   floor division
print("a % b =", a % b)      # 2   remainder
print("a ** 2 =", a ** 2)    # 289 power

# minutes → hours and minutes
total_minutes = 135
print(total_minutes // 60, "hours and", total_minutes % 60, "minutes")

# precedence
print(2 + 3 * 4, (2 + 3) * 4, 2 ** 3 ** 2, -3 ** 2)   # 14 20 512 -9

# assignment shortcuts
balance = 1000
balance += 500
balance -= 200
balance *= 1.05
print("Balance:", balance)   # 1365.0

# comparison and logical operators
age, has_ticket, is_vip = 22, True, False
print(age >= 18 and has_ticket)   # True
print(has_ticket or is_vip)       # True
print(not is_vip)                 # True
marks = 75
print(60 <= marks < 80)           # True (chained comparison)

# membership and identity
print("Py" in "Python", "mango" in ["apple", "mango"])
result = None
print(result is None)

# shopping bill
subtotal = 60 * 5 + 15 * 10 + 850 * 1
discount = subtotal * 10 / 100 if subtotal > 1000 else 0
after_discount = subtotal - discount
gst = after_discount * 0.18
total = after_discount + gst
print("Subtotal:", subtotal)
print("Discount:", discount)
print("GST (18%):", round(gst, 2))
print("Total to pay:", round(total, 2))
