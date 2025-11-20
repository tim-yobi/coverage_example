"""Tests for hello_world module."""

from example.python.hello.world import hello_world


class TestHelloWorld:
    """Test cases for HelloWorld functions."""

    def test_greet(self):
        """Test greet function."""
        assert hello_world.greet("Alice") == "Hello, Alice!"
        assert hello_world.greet("Bob") == "Hello, Bob!"

    def test_greet_multiple(self):
        """Test greet_multiple function."""
        names = ["Alice", "Bob", "Charlie"]
        expected = ["Hello, Alice!", "Hello, Bob!", "Hello, Charlie!"]
        assert hello_world.greet_multiple(names) == expected
        assert hello_world.greet_multiple([]) == []

    def test_calculate_sum(self):
        """Test calculate_sum function."""
        assert hello_world.calculate_sum([1, 2, 3, 4, 5]) == 15
        assert hello_world.calculate_sum([]) == 0
        assert hello_world.calculate_sum([10]) == 10
        assert hello_world.calculate_sum([-1, -2, -3]) == -6

    def test_is_even(self):
        """Test is_even function."""
        assert hello_world.is_even(2) is True
        assert hello_world.is_even(4) is True
        assert hello_world.is_even(0) is True
        assert hello_world.is_even(1) is False
        assert hello_world.is_even(3) is False
        assert hello_world.is_even(-2) is True
        assert hello_world.is_even(-1) is False

    def test_factorial(self):
        """Test factorial function."""
        assert hello_world.factorial(0) == 1
        assert hello_world.factorial(1) == 1
        assert hello_world.factorial(5) == 120
        assert hello_world.factorial(3) == 6

    def test_fibonacci(self):
        """Test fibonacci function."""
        assert hello_world.fibonacci(0) == 0
        assert hello_world.fibonacci(1) == 1
        assert hello_world.fibonacci(2) == 1
        assert hello_world.fibonacci(3) == 2
        assert hello_world.fibonacci(8) == 21
