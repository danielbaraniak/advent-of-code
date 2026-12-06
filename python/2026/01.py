from collections import defaultdict

input_file = "data/input_01.txt"


example_input = [
    57,
    57,
    55,
    57,
    76,
    78,
    57,
    45,
    43,
    78,
    43,
    76,
    43,
    78,
    57,
    45,
    57,
    76,
    43,
    43,
    76,
]


def read_input() -> list[int]:
    with open(input_file) as f:
        numbers = [int(line) for line in f.readlines()]

    return numbers


def part1(numbers: list[int]) -> int:
    c = defaultdict(int)

    for n in numbers:
        c[n] += 1

    sc = sorted(c.items(), key=lambda x: x[1], reverse=True)
    return sc[0][0] * sc[1][0] * sc[2][0]


def part2(numbers: list[int]) -> int:
    c = defaultdict(int)

    for n in numbers:
        c[n] += 1

    sc = sorted(c.items(), key=lambda x: x[1], reverse=False)
    return sc[0][0] * sc[1][0] * sc[2][0]


if __name__ == "__main__":

    numbers = read_input()
    print("Part 1:", part1(numbers))
    print("Part 2:", part2(numbers))
