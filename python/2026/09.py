import numpy as np
from collections import namedtuple
from enum import IntFlag


input_file = "data/input_09.txt"


def read_input() -> np.ndarray:
    with open(input_file) as f:
        lines = [line.strip() for line in f.readlines()]

    board = np.array([[TILES[c] for c in line]
                     for line in lines], dtype=np.uint8)

    return board


def read_example() -> np.ndarray:
    example_input = """
..........
.|.F..|...
..|....-..
...L.F-..J
L...#...-.
.....-...|
..7#L..|..
|.........
..||..-.-.
..........
"""

    lines: list[str] = [line.strip()
                        for line in example_input.strip().split("\n")]

    board = np.array([[TILES[c] for c in line]
                     for line in lines], dtype=np.uint8)

    return board


class Cardinal(IntFlag):
    #     ENWS
    S = 0b0001
    N = 0b0100
    E = 0b1000
    W = 0b0010


DIRECTIONS = (
    ((-1, 0), Cardinal.S),
    ((1, 0),  Cardinal.N),
    ((0, -1), Cardinal.E),
    ((0, 1),  Cardinal.W),
)

Tile = namedtuple("Tile", ["representation", "mask", "price"])
ALL_TILES = (
    #           ENWS
    Tile("#", 0b0000, 0),
    Tile(".", 0b1111, 0),
    Tile("|", Cardinal.N | Cardinal.S, 2),
    Tile("-", Cardinal.E | Cardinal.W, 3),
    Tile("F", Cardinal.S | Cardinal.E, 5),
    Tile("7", Cardinal.W | Cardinal.S, 7),
    Tile("L", Cardinal.N | Cardinal.E, 11),
    Tile("J", Cardinal.N | Cardinal.W, 13),
)

TILES = frozendict((t.representation, t.mask) for t in ALL_TILES)
PRICE = frozendict((t.mask, t.price) for t in ALL_TILES)


def add_coordinates(position, offset):
    return position[0] + offset[0], position[1] + offset[1]


def flip_direction(mask: np.u8):
    return ((mask << 2) | (mask >> 2)) & 0b1111


def resolve_tile(board: np.ndarray, position, is_in_bounds):

    if board[position] != TILES["."]:
        return False

    possible_directions = 0b0000
    required_directions = 0b0000

    for direction, mask in DIRECTIONS:
        neigbour_position = add_coordinates(position, direction)
        if not is_in_bounds(neigbour_position):
            continue

        neighbour = board[neigbour_position]

        if neighbour & mask:
            if neighbour != TILES["."]:
                required_directions |= flip_direction(mask)
            possible_directions |= flip_direction(mask)

    if required_directions.bit_count() == 2:
        board[position] = required_directions
        return True
    elif possible_directions.bit_count() == 2:
        board[position] = possible_directions
        return True
    else:
        return False


def part1(board: np.ndarray) -> int:
    # # is an obstruction; no traces can pass through this tile.
    # . is a damaged trace. A trace clearly was supposed to be here, but you can't tell what shape it needs to be.
    # | is a vertical trace. It connects to the tiles above and below it.
    # - is a horizontal trace. It connects to its left and right.

    # The last four types of tiles are all corner-shaped traces:

    # F connects to the tile below it and the tile to the right.
    # 7 connects to the tile below it and the tile to the left.
    # L connects to the tile above it and the tile to the right.
    # J connects to the tile above it and the tile to the left.

    def in_bounds(position: tuple[int, int]) -> bool:
        r, c = position
        rows, cols = board.shape
        return 0 <= r < rows and 0 <= c < cols

    was_modified = True
    while was_modified:
        was_modified = False
        for position, _ in np.ndenumerate(board):
            was_modified |= resolve_tile(board, position, in_bounds)

    return calculate_price(board)


def calculate_price(board):
    return sum(PRICE[val]*(1 + r + 1000*c) for (r, c), val in np.ndenumerate(board))


def print_board(board):
    tiles = frozendict((t.mask, t.representation) for t in ALL_TILES)
    text = "\n".join("".join(tiles[v] for v in row) for row in board)
    print(text)


def part2(board: np.ndarray) -> int:
    ...


if __name__ == "__main__":
    print("Part 1 example:", part1(read_example()))
    print("Part 1:", part1(read_input()))
    # print("Part 2 example:", part2(read_example()))
    # print("Part 2:", part2(read_input()))
