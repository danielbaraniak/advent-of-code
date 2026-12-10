import numpy as np
from collections import deque, namedtuple
from enum import Enum
from heapq import heappop, heappush, heapify
from functools import reduce


input_file = "data/input_10.txt"


def read_input() -> np.ndarray:
    with open(input_file) as f:
        file_content = f.read()

    mazes: list[str] = [line.strip()
                        for line in file_content.strip().split("\n\n")]

    boards = [np.array([[c for c in line]
                       for line in maze.split("\n")]) for maze in mazes]

    return boards


def read_example() -> np.ndarray:
    example_input = """
###################
#@#...#@....#@....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################

#########################
#@..#.#@....#@..#.#@....#
#.###.#.#####.#.#.#####.#
#.....#.#...#.#.#.#.#...#
#####.#.#.###.###.#.#.###
#....S#....S#....S#....S#
#########################

#########################
#@..#...#@....#.#@......#
#.#.#.#.#.#####.#.#.#####
#.#...#.#.#.....#.#.....#
#.#######.#.###.#.#####.#
#...#...#.#...#.#.#...#.#
#.#.#.###.###.#.#.###.#.#
#.#....S#.....#S#...#..S#
#########################
"""

    mazes: list[str] = [line.strip()
                        for line in example_input.strip().split("\n\n")]

    boards = [np.array([[c for c in line]
                       for line in maze.split("\n")]) for maze in mazes]

    return boards


DIRECTIONS = (
    (-1, 0),
    (1, 0),
    (0, -1),
    (0, 1),
)


def find_starts(maze):
    starts = []
    for position, val in np.ndenumerate(maze):
        if val == "@":
            starts.append(position)

    return starts


def solve_maze(maze: np.ndarray, start_position: tuple[int, int]):
    visited = np.full(maze.shape, np.iinfo(np.uint32).max, dtype=np.uint32)
    to_process = [(0, start_position)]

    heapify(to_process)

    def next_position(position, offset):
        r, c = position
        r_d, c_d = offset
        new_r, new_c = r + r_d, c + c_d

        rows, cols = maze.shape

        if 0 <= new_r < rows and 0 <= new_c < cols:
            return new_r, new_c
        else:
            return None

    while True:
        distance, position = heappop(to_process)
        if maze[position] == "S":
            return distance

        for offset in DIRECTIONS:
            new_position = next_position(position, offset)

            if not new_position or maze[new_position] == "#":
                continue

            next_distance = distance + 1

            if next_distance < visited[new_position]:
                visited[new_position] = next_distance
                heappush(to_process, (next_distance, new_position))


def part1(mazes: np.ndarray) -> int:
    result = 1

    for maze in mazes:
        start_points = find_starts(maze)
        result *= sum(solve_maze(maze, start_point)
                      for start_point in start_points)

    return result


def part2(board: np.ndarray) -> int:
    ...


if __name__ == "__main__":
    print("Part 1 example:", part1(read_example()))
    print("Part 1:", part1(read_input()))
    # print("Part 2 example:", part2(read_example()))
    # print("Part 2:", part2(read_input()))
