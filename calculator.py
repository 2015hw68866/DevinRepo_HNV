"""Simple calculator app supporting basic arithmetic operations."""


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ZeroDivisionError("cannot divide by zero")
    return a / b


OPERATIONS = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide,
}


def calculate(a, operator, b):
    """Apply `operator` to operands `a` and `b`."""
    if operator not in OPERATIONS:
        raise ValueError(f"unsupported operator: {operator!r} (use one of {''.join(OPERATIONS)})")
    return OPERATIONS[operator](a, b)


def parse_input(text):
    """Parse 'a op b' input like '3 + 4' into (a, op, b)."""
    parts = text.split()
    if len(parts) != 3:
        raise ValueError("expected input in the form: <number> <operator> <number>")
    a, operator, b = parts
    return float(a), operator, float(b)


def main():
    print("Simple Calculator")
    print("Enter expressions like '3 + 4'. Operators: + - * /")
    print("Type 'q' or 'quit' to exit.")

    while True:
        try:
            text = input("> ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break
        if not text:
            continue
        if text.lower() in ("q", "quit", "exit"):
            break
        try:
            a, operator, b = parse_input(text)
            result = calculate(a, operator, b)
        except (ValueError, ZeroDivisionError) as e:
            print(f"Error: {e}")
            continue
        print(result if result != int(result) else int(result))


if __name__ == "__main__":
    main()
