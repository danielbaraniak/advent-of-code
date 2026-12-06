from collections import defaultdict

input_file = "data/input_03.txt"


GROUND = '.'
TREE = '#'


def read_input() -> list[str]:
    with open(input_file) as f:
        lines = [line.strip() for line in f.readlines()]
        lines = [line for line in lines if line]

    return lines


def read_example() -> list[str]:
    example_input = """
..#....
....#..
.#....#
...#...
#....#.
..#....
....#.."""

    lines = [line.strip() for line in example_input.splitlines()]
    lines = [line for line in lines if line]

    return lines


def part1(area: list[str]) -> int:
    w = len(area[0])
    h = len(area)
    squere_counter = 0

    for j, row in enumerate(area[:-1]):
        for i, block in enumerate(row[:-1]):
            if block == GROUND:
                continue

            for k, block_2 in enumerate(row[i+1:], i+1):
                if block_2 == TREE:
                    diff = k - i

                    if j + diff < h and area[j+diff][i] == TREE and area[j+diff][i+diff] == TREE:
                        squere_counter += 1

    return squere_counter


def part2(area: list[str]) -> int:
    w = len(area[0])
    h = len(area)
    squere_counter = 0

    def is_tree(coord: complex):
        return 0 <= coord.real < w and 0 <= coord.imag < h and area[round(coord.imag)][round(coord.real)] == TREE

    for j, row in enumerate(area[:-1]):
        for i, block in enumerate(row[:-1]):
            if block == GROUND:
                continue

            primary_tree_coord = complex(i, j)

            for j2, row_2 in enumerate(area[j:], j):
                for i2, block_2 in enumerate(row_2[i+1:], i+1):

                    if block_2 != TREE:
                        continue

                    secondary_tree_cord = complex(i2, j2)
                    offset = secondary_tree_cord - primary_tree_coord
                    third_offset = complex(-offset.imag, offset.real)
                    fourth_offset = offset + third_offset

                    if is_tree(primary_tree_coord + third_offset) and is_tree(primary_tree_coord + fourth_offset):
                        squere_counter += 1

    return squere_counter


if __name__ == "__main__":

    area = read_input()
    # print("Part 1 example:", part1(read_example()))
    print("Part 1:", part1(area))
    # print("Part 2 example:", part2(read_example()))
    print("Part 2:", part2(area))
