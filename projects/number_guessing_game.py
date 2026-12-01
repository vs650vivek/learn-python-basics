"""Mini Project 1: Number Guessing Game

The computer picks a secret number. You guess until you find it.
Concepts: random, while loops, if/elif/else, input validation, functions.

Run:  python projects/number_guessing_game.py
"""

import random

LEVELS = {
    "1": ("Easy", 1, 50, 10),       # name, lowest, highest, attempts
    "2": ("Medium", 1, 100, 7),
    "3": ("Hard", 1, 500, 9),
}


def choose_level():
    print("Choose a level:")
    for key, (name, low, high, tries) in LEVELS.items():
        print(f"  {key}. {name:<6} (1–{high}, {tries} attempts)")
    while True:
        choice = input("Your choice (1/2/3): ").strip()
        if choice in LEVELS:
            return LEVELS[choice]
        print("Please type 1, 2 or 3.")


def get_guess(low, high):
    while True:
        text = input(f"Guess a number between {low} and {high}: ").strip()
        try:
            guess = int(text)
        except ValueError:
            print("  That's not a whole number. Try again.")
            continue
        if low <= guess <= high:
            return guess
        print(f"  Out of range! Stay between {low} and {high}.")


def play():
    name, low, high, max_tries = choose_level()
    secret = random.randint(low, high)
    print(f"\n{name} level: I'm thinking of a number between {low} and {high}.")

    for attempt in range(1, max_tries + 1):
        guess = get_guess(low, high)
        if guess == secret:
            print(f"🎉 Correct! You found {secret} in {attempt} attempt(s).")
            return True
        hint = "Too low ⬆️" if guess < secret else "Too high ⬇️"
        left = max_tries - attempt
        print(f"  {hint}  ({left} attempt(s) left)")

    print(f"😢 Out of attempts! The number was {secret}.")
    return False


def main():
    print("=" * 40)
    print("      🎯 NUMBER GUESSING GAME 🎯")
    print("=" * 40)
    wins = games = 0
    while True:
        games += 1
        if play():
            wins += 1
        print(f"Score: {wins} win(s) out of {games} game(s)")
        again = input("\nPlay again? (y/n): ").strip().lower()
        if again != "y":
            print("Thanks for playing! 👋")
            break


if __name__ == "__main__":
    main()
