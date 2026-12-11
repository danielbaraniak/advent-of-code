from itertools import product
from collections.abc import Callable
import re
from functools import partial
from dataclasses import dataclass, field
from collections import defaultdict


lazy import matplotlib.pyplot as plt

input_file = "data/input_11.txt"


def read_input() -> list[str]:
    with open(input_file) as f:
        return f.readlines()


def read_example() -> list[str]:
    example_input = """
acc = acc + 48 if acc < 460
acc = 1538 - acc
acc = 2109 - acc if acc > 1055
acc = acc + 513
acc = acc + -8 if acc > 1554
acc = 3937 - acc
acc = 4773 - acc if acc > 2385
acc = acc + 1 if acc > 2380
acc = 4765 - acc if acc < 2382
acc = acc + -1 if acc < 2384
acc = 4769 - acc if acc < 2385
acc = acc + -359
"""

    return example_input.strip().split("\n")


def parse_predicate(predicate: str, acc) -> bool:
    match predicate.split():
        case ["acc", "<", num]:
            return acc < int(num)
        case ["acc", ">", num]:
            return acc > int(num)
        case _:
            raise ValueError(f"Unknown operation: {predicate!r}")


def execute_instruction(acc: int, instruction: str) -> int:
    parts = instruction.split(" = ", maxsplit=1)[1].split(" if ",  maxsplit=1)

    predicate = True
    if len(parts) == 2:
        predicate = parse_predicate(parts[1], acc)

    match parts[0].split():
        case ["acc", "+", num] | [num, "+", "acc"]:
            return acc + int(num) if predicate else acc
        case ["acc", "-", num]:
            return acc - int(num) if predicate else acc
        case [num, "-", "acc"]:
            return int(num) - acc if predicate else acc
        case _:
            raise ValueError(f"Unknown operation: {instruction!r}")


def part1(instructions: list[str]) -> int:
    acc = 2026

    for instruction in instructions:
        acc = execute_instruction(acc, instruction)

    return acc


def part2(instructions: list[str]) -> int:
    pass


if __name__ == "__main__":

    hints = read_input()
    print("Part 1 example:", part1(read_example()))
    print("Part 1:", part1(hints))
    # print("Part 2 example:", part2(read_example()))
    # print("Part 2:", part2(hints))
