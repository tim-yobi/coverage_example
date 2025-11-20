"""Hello World module with various utility functions."""

from typing import List


def greet(name: str) -> str:
    """Return a greeting message for the given name."""
    return f"Hello, {name}!"


def greet_multiple(names: List[str]) -> List[str]:
    """Return greeting messages for multiple names."""
    return [greet(name) for name in names]


def calculate_sum(numbers: List[int]) -> int:
    """Calculate the sum of a list of numbers."""
    return sum(numbers)


def is_even(number: int) -> bool:
    """Check if a number is even."""
    return number % 2 == 0


def factorial(n: int) -> int:
    """Calculate factorial of a number."""
    if n <= 1:
        return 1
    return n * factorial(n - 1)


def fibonacci(n: int) -> int:
    """Calculate nth Fibonacci number."""
    if n <= 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fibonacci(n - 1) + fibonacci(n - 2)


def main():
    """Main function to demonstrate the module."""
    print(greet("World"))
    print(greet_multiple(["Alice", "Bob", "Charlie"]))
    print(f"Sum of [1,2,3,4,5]: {calculate_sum([1, 2, 3, 4, 5])}")
    print(f"Is 4 even? {is_even(4)}")
    print(f"Is 5 even? {is_even(5)}")
    print(f"5! = {factorial(5)}")
    print(f"8th Fibonacci: {fibonacci(8)}")


if __name__ == "__main__":
    main()
