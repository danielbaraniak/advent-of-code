from collections import defaultdict
from itertools import cycle, batched, zip_longest, combinations
from functools import cache
from math import sqrt

input_file = "data/input_04.txt"


def read_input() -> list[str]:
    with open(input_file) as f:
        lines = [line.strip() for line in f.readlines()]
        lines = [line for line in lines if line]

    return lines


def read_example() -> list[str]:
    example_input = """
162,817,812
57,618,57
906,360,560
592,479,940
352,342,300
466,668,158
542,29,236
431,825,988
739,650,466
52,470,668
216,146,977
819,987,18
117,168,530
805,96,715
346,949,466
970,615,88
941,993,340
862,61,35
984,92,344
425,690,689
"""

    lines: list[str] = [line.strip()
                        for line in example_input.strip().splitlines()]
    boxes = []
    for line in lines:
        c = line.split(",")
        boxes.append(int(c[0]), int(c[1]), int(c[2]))

    return boxes


def part1(boxes: list[tuple[int, int, int]]) -> int:
    distances = [(euclid_distance(p1, p2), p1, p2)
                 for p1, p2 in combinations(boxes, 2)]

    edges = set()

    for dist, p1, p2 in sorted(distances):
        edges.add({p1, p2})


def euclid_distance(p1, p2):
    x1, y1, z1 = p1
    x2, y2, z2 = p2

    return sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2 + (z2 - z1) ** 2)


def part2(barcodes: list[str]) -> int:

    return 0


if __name__ == "__main__":

    area = read_input()
    # print("Part 1 example:", part1(read_example()))
    # print("Part 1:", part1(area))
    print("Part 2 example:", part2(read_example()))
    print("Part 2:", part2(area))
