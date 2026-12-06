from itertools import product

import re
from functools import partial

input_file = "data/input_05.txt"


def read_input() -> list[str]:
    with open(input_file) as f:
        lines = [line.strip() for line in f.readlines()]
        buttons: list[str] = lines[0].split()

        operations = [parse_token(button) for button in buttons]
    return operations


def parse_token(raw: str):
    TOKEN_RE = re.compile(r"->|\d+|[*/]|[a-z]+")

    inner = raw.strip("[]")
    match TOKEN_RE.findall(inner):
        case [a] if a.isdigit():
            return partial(append_digit, a=int(a))
        case ["*", a]:
            return partial(multiply, a=int(a))
        case ["/", a]:
            return partial(divide, a=int(a))
        case [a, "->", b]:
            return partial(replace, a=int(a), b=int(b))
        case ["oct"]:
            return octal
        case ["bksp"]:
            return backspace
        case _:
            raise ValueError(f"Unknown operation: {raw!r}")


def read_example() -> list[str]:
    example_input = """
[9] [*9] [/2] [1->9] [oct] [bksp]
"""

    buttons: list[str] = [button.strip()
                          for button in example_input.strip().split()]

    operations = [parse_token(button) for button in buttons]
    return operations


def append_digit(base, a):
    return base * 10 + a


def multiply(base, a):
    return base * a


def divide(base, a):
    return base // a


def replace(base, a, b):
    return int(str(base).replace(str(a), str(b)))


def octal(base: int) -> int:
    return int(oct(base)[2:])


def backspace(base) -> int:
    return base // 10


def part1(operations) -> int:
    programs = [*product(operations, repeat=n) for n in range(1, 4)]

    results = set()
    for program in programs:
        base = 0
        for op in program:
            base = op(base)
        results.add(base)

    return sum(results)


def part2(operations: list) -> int:

    def press_all_buttons(base) -> set:
        return {
            res
            for op in operations
            if (res := op(base)) <= 9999
        }

    already_displayed = {0}
    to_be_processed = {0}

    for _ in range(10000):
        just_displayed = {*press_all_buttons(num) for num in to_be_processed}

        new_numbers = just_displayed - already_displayed
        if new_numbers:
            already_displayed |= new_numbers
            to_be_processed = new_numbers
        else:
            return sum(already_displayed)

    raise RuntimeError("Loop exceeded max iterations")


if __name__ == "__main__":

    area = read_input()
    print("Part 1 example:", part1(read_example()))
    print("Part 1:", part1(area))
    print("Part 2 example:", part2(read_example()))
    print("Part 2:", part2(area))
