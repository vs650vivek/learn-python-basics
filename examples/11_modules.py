"""Lesson 11: Modules & packages."""

import math
import random
import statistics
from datetime import date, datetime, timedelta

# math
print(math.sqrt(144), math.ceil(4.2), math.floor(4.8), math.factorial(5), math.gcd(24, 36))
print(f"Area of circle (r=7): {math.pi * 7 ** 2:.2f}")

# random (seed makes the results repeatable)
random.seed(42)
print("Dice roll:", random.randint(1, 6))
print("Random choice:", random.choice(["red", "green", "blue", "yellow"]))
otp = random.randint(100000, 999999)
print("OTP:", otp)

# datetime
print("Today:", date.today())
print("Now:", datetime.now().strftime("%d-%m-%Y %H:%M"))
print(date(2026, 8, 15).strftime("%A, %d %B %Y"))
print("30 days after 1 Dec 2026:", date(2026, 12, 1) + timedelta(days=30))
print("Days alive (born 15-08-2000, on 01-12-2026):", (date(2026, 12, 1) - date(2000, 8, 15)).days)
print(datetime.strptime("25-12-2026", "%d-%m-%Y").date())

# statistics
marks = [78, 92, 85, 64, 92]
print("mean / median / mode:", statistics.mean(marks), statistics.median(marks), statistics.mode(marks))

# a tiny dice game


def roll_dice():
    return random.randint(1, 6)


player, computer = roll_dice(), roll_dice()
print(f"You rolled {player}, computer rolled {computer}.")
if player > computer:
    print("You win! 🎉")
elif player < computer:
    print("Computer wins! 🤖")
else:
    print("It's a tie!")

if __name__ == "__main__":
    print("(This line runs only when the file is executed directly.)")
