"""Simple arithmetic calculator."""


def add(a: float, b: float) -> float:
    return a + b


def subtract(a: float, b: float) -> float:
    return a - b


def multiply(a: float, b: float) -> float:
    return a * b


def divide(a: float, b: float) -> float:
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


def calculate(a: float, operator: str, b: float) -> float:
    operations = {
        "+": add,
        "-": subtract,
        "*": multiply,
        "/": divide,
    }

    if operator not in operations:
        raise ValueError(f"Unsupported operator: {operator}")

    return operations[operator](a, b)


if __name__ == "__main__":
    print("10 + 5 =", calculate(10, "+", 5))
    print("10 - 5 =", calculate(10, "-", 5))
    print("10 * 5 =", calculate(10, "*", 5))
    print("10 / 5 =", calculate(10, "/", 5))
