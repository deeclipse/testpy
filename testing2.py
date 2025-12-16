def add(a, b):
    """Add two numbers."""
    return a + b


def test_add():
    """Test the add function."""
    assert add(2, 3) == 5
    assert add(-1, 1) == 0
    assert add(0, 0) == 0


def test_add_floats():
    """Test add with float values."""
    assert add(1.5, 2.5) == 4.0


if __name__ == "__main__":
    test_add()
    test_add_floats()
    print("All tests passed!")