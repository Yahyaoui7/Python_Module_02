"""
Exercise 1: Different Types of Problems
Demonstrate common Python exceptions in a smart garden context.
"""


def garden_operations():
    """Trigger and catch different built-in exception types."""

    try:
        print("Testing ValueError...")
        int("abc")
    except ValueError:
        print("Caught ValueError: invalid literal for int()\n")

    try:
        print("Testing ZeroDivisionError...")
        _ = 10 / 0
    except ZeroDivisionError:
        print("Caught ZeroDivisionError: division by zero\n")

    try:
        print("Testing FileNotFoundError...")
        open("missing.txt")
    except FileNotFoundError:
        print("Caught FileNotFoundError: No such file 'missing.txt'\n")
    try:
        print("Testing KeyError...")
        missing = {}
        missing["_plant"]
    except KeyError:
        print("Caught KeyError: 'missing\\_plant'\n")

    try:
        int("abc")
        _ = 10 / 0
        open("missing.txt")
    except (ValueError, ZeroDivisionError, FileNotFoundError):
        print("Caught an error, but program continues!\n")


def test_error_types():
    """Run the demo and show that the program continues after each error."""

    print("=== Garden Error Types Demo ===\n")
    garden_operations()
    print("All error types tested successfully!")


test_error_types()
