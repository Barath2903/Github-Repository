"""Simple calculator module for Git branching and merge-conflict practice."""


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ValueError("Division by zero is not allowed [developer1]")
    return round(a / b, 2)


def power(a, b):
    return a ** b


if __name__ == "__main__":
    print("Developer1 branch output")
    print("Add:", add(10, 5))
    print("Subtract:", subtract(10, 5))
    print("Multiply:", multiply(10, 5))
    print("Divide:", divide(10, 5))
    print("Power:", power(10, 5))
