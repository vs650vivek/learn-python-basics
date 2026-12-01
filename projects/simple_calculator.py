"""Mini Project 2: Simple Calculator

A menu-driven calculator that keeps a history of calculations.
Concepts: functions, dictionaries of functions, loops, error handling.

Run:  python projects/simple_calculator.py
"""


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ZeroDivisionError("You can't divide by zero.")
    return a / b


def power(a, b):
    return a ** b


def percent(a, b):
    """What is a% of b?"""
    return a / 100 * b


OPERATIONS = {
    "1": ("Add", "+", add),
    "2": ("Subtract", "-", subtract),
    "3": ("Multiply", "×", multiply),
    "4": ("Divide", "÷", divide),
    "5": ("Power", "^", power),
    "6": ("Percent (a% of b)", "% of", percent),
}


def get_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("  Please enter a valid number.")


def format_number(x):
    """Show 5.0 as 5, but keep decimals like 2.5."""
    return str(int(x)) if float(x).is_integer() else f"{x:.4f}".rstrip("0")


def show_menu():
    print("\n--- MENU ---")
    for key, (name, _, _) in OPERATIONS.items():
        print(f"  {key}. {name}")
    print("  h. Show history")
    print("  q. Quit")


def main():
    print("🧮 Welcome to the Python Calculator!")
    history = []
    while True:
        show_menu()
        choice = input("Choose an option: ").strip().lower()

        if choice == "q":
            print("Goodbye! 👋")
            break
        if choice == "h":
            print("\n📜 History:" if history else "\nNo calculations yet.")
            for i, line in enumerate(history, start=1):
                print(f"  {i}. {line}")
            continue
        if choice not in OPERATIONS:
            print("Invalid option. Try again.")
            continue

        name, symbol, func = OPERATIONS[choice]
        a = get_number("Enter first number: ")
        b = get_number("Enter second number: ")
        try:
            result = func(a, b)
        except ZeroDivisionError as error:
            print(f"❌ {error}")
            continue
        line = f"{format_number(a)} {symbol} {format_number(b)} = {format_number(result)}"
        history.append(line)
        print(f"✅ {line}")


if __name__ == "__main__":
    main()
