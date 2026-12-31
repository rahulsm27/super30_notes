"""Add two numbers."""


def add(a: float, b: float) -> float:
    """Return the sum of a and b."""
    return a + b


if __name__ == "__main__":
    x = float(input("First number: "))
    y = float(input("Second number: "))
    print(f"{x} + {y} = {add(x, y)}")
