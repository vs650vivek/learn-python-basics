"""Lesson 07: Loops."""

# for loop with range
for i in range(1, 6):
    print(i, end=" ")
print()

# multiplication table
n = 7
for i in range(1, 11):
    print(f"{n} x {i:2} = {n * i}")

# running total, counting, maximum
total = 0
for num in range(1, 101):
    total += num
print("Sum of 1 to 100 =", total)

marks = [45, 82, 30, 67, 91, 28, 55]
passed = 0
highest = marks[0]
for m in marks:
    if m >= 35:
        passed += 1
    if m > highest:
        highest = m
print(f"{passed} of {len(marks)} passed; highest = {highest}")

# while loop: years to double money at 8%
amount, years = 10000, 0
while amount < 20000:
    amount *= 1.08
    years += 1
print(f"It takes {years} years. Final amount: ₹{amount:,.2f}")

# break and continue
for n in range(1, 50):
    if n % 7 == 0:
        print("First multiple of 7:", n)
        break
print("Even numbers:", end=" ")
for n in range(1, 11):
    if n % 2 != 0:
        continue
    print(n, end=" ")
print()

# loop else
target = 10
for n in [4, 8, 15, 16, 23, 42]:
    if n == target:
        print("Found!")
        break
else:
    print(target, "not found")

# patterns
for i in range(1, 5):
    print("*" * i)
rows = 4
for i in range(1, rows + 1):
    print(" " * (rows - i) + "*" * (2 * i - 1))

# enumerate and zip
for i, (name, mark) in enumerate(zip(["Aarav", "Diya", "Kabir"], [78, 92, 85]), start=1):
    print(f"{i}. {name}: {mark}")

# primes up to 50
primes = []
for num in range(2, 51):
    for divisor in range(2, int(num ** 0.5) + 1):
        if num % divisor == 0:
            break
    else:
        primes.append(num)
print("Primes:", primes)
