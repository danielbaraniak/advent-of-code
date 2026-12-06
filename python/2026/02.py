from itertools import cycle
from collections import defaultdict
from itertools import pairwise

input_file = "data/input_02.txt"


example_program = "vvvvvv"

waypoints = {s: i for i, s in enumerate("roygbv")}
waypoints_len = len(waypoints)


def read_input() -> str:
    with open(input_file) as f:
        return f.readlines()[0].strip()


def part1(program: str) -> int:

    waypoints = {s: i for i, s in enumerate("roygbv")}
    waypoints_len = len(waypoints)

    total_distance = 0
    last_position = 0
    for instruction in program:
        next_position = waypoints[instruction]
        total_distance += (next_position -
                           last_position) % waypoints_len or waypoints_len
        last_position = next_position

    return total_distance


def part2(instructions: list[int]) -> int:
    waypoints = {s: i for i, s in enumerate("roygbv")}

    c = defaultdict(int)
    for n in instructions:
        c[n] += 1

    total_distance = 0
    last_position = 0

    for _ in instructions:
        dist = 7
        for colour in "vbgyorvbgyor"[5 - last_position:]:
            dist -= 1
            if c[colour] > 0:
                c[colour] -= 1
                total_distance += dist
                last_position = waypoints[colour]
                break
    return total_distance


if __name__ == "__main__":

    numbers = read_input()
    print("Part 1 example:", part1(example_program))
    print("Part 1:", part1(numbers))
    print("Part 2 example:", part2("rybryb"))
    print("Part 2:", part2(numbers))
