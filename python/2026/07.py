from itertools import product
from collections.abc import Callable
import re
from functools import partial
from dataclasses import dataclass, field
from collections import defaultdict


lazy import matplotlib.pyplot as plt

input_file = "data/input_07.txt"


def read_input() -> list[str]:
    with open(input_file) as f:
        hints = [parse_hint(hint.strip()) for hint in f.readlines()]

    hints_dict = {}

    for hint in hints:
        hint.graph = hints_dict
        hints_dict[hint.id] = hint

    return hints_dict


@dataclass
class Hint:
    id: str
    coord: complex = None
    graph: dict[str, Hint] = None
    search_function: partial = None
    references: set[str] = field(default_factory=set)
    alternative_functions: list[partial] = field(default_factory=list)

    def find_coords(self) -> complex:
        if self.coord:
            return self.coord
        self.coord = self.search_function(self.graph)
        return self.coord


def between(graph: dict[str, Hint], h1: str, h2: str) -> complex:
    c1 = graph[h1].find_coords()
    c2 = graph[h2].find_coords()
    # x =  (c1 + c2) / 2
    # 2x = c1 + c2
    # c1 = 2x - c2
    return (c1 + c2) / 2


def between_reverse(graph: dict[str, Hint], middle: str, other: str) -> complex:
    c1 = graph[middle].find_coords()
    c2 = graph[other].find_coords()
    # x =  (c1 + c2) / 2
    # 2x = c1 + c2
    # c1 = 2x - c2
    return 2 * c1 - c2


def offset(graph: dict[str, Hint], h1: str, offset: complex) -> complex:
    c1 = graph[h1].find_coords()
    return c1 + offset


def to_complex(raw: str):
    parts = raw.split(",")
    return complex(int(parts[0]), int(parts[1]))


def parse_hint(raw: str) -> list[Hint]:
    tokens = raw.strip().split()

    match tokens:
        case [id, "is", "at", location]:
            return Hint(id=id, coord=to_complex(location))
        case [id, "is", distance, "from", other_id]:
            return Hint(id=id,
                        references={other_id},
                        search_function=partial(offset, h1=other_id, offset=to_complex(distance)))
        case [id, "is", "between", a, "and", b]:
            return Hint(id=id, references={a, b}, search_function=partial(between, h1=a, h2=b))
        case _:
            raise ValueError(f"Unknown operation: {raw!r}")


def read_example() -> list[str]:
    example_input = """
A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B
"""

    hints = [parse_hint(hint) for hint in example_input.strip().split("\n")]

    hints_dict = {}

    for hint in hints:
        hint.graph = hints_dict
        hints_dict[hint.id] = hint

    return hints_dict


def part1(hints: dict[str, Hint]) -> int:
    TARGET = "SHOVEL"
    return hints[TARGET].find_coords()


def part2(hints: dict[str, Hint]) -> int:
    pass


def bfs(hints, start):
    pass


if __name__ == "__main__":

    hints = read_input()
    print("Part 1 example:", part1(read_example()))
    # print("Part 1:", part1(hints))
    # print("Part 2 example:", part2(read_example()))
    print("Part 2:", part2(hints))
