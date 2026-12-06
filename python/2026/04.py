from collections import defaultdict
from itertools import cycle, batched, zip_longest
from functools import cache

input_file = "data/input_04.txt"


def read_input() -> list[str]:
    with open(input_file) as f:
        lines = [line.strip() for line in f.readlines()]
        lines = [line for line in lines if line]

    return lines


def read_example() -> list[str]:
    example_input = """
rro??
?g
?g???
??r?????
??g?
??
yy?v?o
???v
b?g??
?y??v?or
????r?o
??
?????
?r??v?r
"""

    lines = [line.strip() for line in example_input.strip().splitlines()]

    return lines


def part1(barcodes: list[str]) -> int:
    all_instructions = []
    for barcode in barcodes:
        all_instructions += [extend_instructions(barcode, "")]

    return sum(len(i) for i in all_instructions)


@cache
def extend_instructions(barcode, instructions):
    colour = barcode[len(instructions)]
    if colour != '?':
        instructions += colour
        if validate_instruction(barcode, instructions):
            return instructions
        else:
            return extend_instructions(barcode, instructions)
    else:
        shortest_valid_instruction = ''
        for c in "roybgv":
            ext_instructions = instructions + c
            if validate_instruction(barcode, ext_instructions):
                return ext_instructions
            if new_instructions := extend_instructions(barcode, ext_instructions):
                if not shortest_valid_instruction or len(shortest_valid_instruction) > len(new_instructions):
                    shortest_valid_instruction = new_instructions
        return shortest_valid_instruction


def validate_instruction(barcode, instructions):
    return all(b == i or b == '?' for b, i in zip(barcode, cycle(instructions)))


def part2(barcodes: list[str]) -> int:
    barcode = ''.join(barcodes)
    for n in range(1, len(barcode) + 1):
        groups = batched(barcode, n=n)

        if all(are_colours_matching(colours_at_position) for colours_at_position in zip_longest(*groups, fillvalue='?')):
            return n


def are_colours_matching(colours: list) -> bool:
    color_set = set(colours)

    match len(color_set):
        case 1: return True
        case 2 if '?' in color_set: return True
        case _: return False


if __name__ == "__main__":

    area = read_input()
    # print("Part 1 example:", part1(read_example()))
    # print("Part 1:", part1(area))
    print("Part 2 example:", part2(read_example()))
    print("Part 2:", part2(area))
