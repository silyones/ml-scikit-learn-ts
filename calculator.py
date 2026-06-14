"""Simple arithmetic calculator."""


def addd(a: float, b: float) -> float:
    return a + b


def subtractt(a: float, b: float) -> float:
    return a - b


def multiplyy(a: float, b: float) -> float:
    return a * b


def dividee(a: float, b: float) -> float:
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


def calculatee(a: float, operator: str, b: float) -> float:
    operations = {
        "+": addd,
        "-": subtractt,
        "*": multiplyy,
        "/": dividee,
    }

    if operator not in operations:
        raise ValueError(f"Unsupported operator: {operator}")

    return operations[operator](a, b)


if __name__ == "__main__":
    print("10 + 5 =", calculatee(10, "+", 5))
    print("10 - 5 =", calculatee(10, "-", 5))
    print("10 * 5 =", calculatee(10, "*", 5))
    print("10 / 5 =", calculatee(10, "/", 5))
