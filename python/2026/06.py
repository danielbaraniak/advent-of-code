from itertools import product, accumulate, combinations

import re
from collections import defaultdict
from copy import deepcopy
from functools import partial
from collections import namedtuple
from dataclasses import dataclass

lazy import matplotlib.pyplot as plt


input_file = "data/input_06.txt"


def read_input() -> list[str]:
    with open(input_file) as f:
        lines = f.readlines()

    graph = defaultdict(set)

    for line in lines:
        splitted = line.split('-', 2)
        l = int(splitted[0])
        for r in splitted[1].split(','):
            r = int(r)
            graph[l].add(r)
            graph[r].add(l)

    return graph


def read_example() -> list[str]:
    example_input = """
7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
"""

    graph = defaultdict(set)

    for line in example_input.strip().split():
        splitted = line.split('-', 2)
        l = int(splitted[0])
        for r in splitted[1].split(','):
            r = int(r)
            graph[l].add(r)
            graph[r].add(l)

    return graph


def part1(graph: dict[int, set[int]]) -> int:
    while len(graph) > 1:
        graph = remove_layer(graph)

    for node in graph:
        return node


def remove_layer(graph: dict[int, set[int]]):
    reduced_graph = deepcopy(graph)

    for l, edges in graph.items():
        if len(edges) == 4:
            continue

        for node in reduced_graph[l]:
            reduced_graph[node].remove(l)

        del reduced_graph[l]

    return reduced_graph


def bfs(graph: dict[int, set[int]], start, end):
    to_visit = [(start, 0)]
    visited = []

    while to_visit:
        current, distance = to_visit.pop(0)

        if current == end:
            return distance

        next_dist = distance + 1

        for node in graph[current]:
            if not node in (n for n, d in to_visit) and node not in visited:
                to_visit.append((node, next_dist))
        visited.append(current)


@dataclass
class Node:
    id: int
    coord: complex
    dist_to_target: int = None

    def perimeter(self) -> set[complex]:

        perimeter = set()
        for dx in range(self.dist_to_target//2 + 1):
            dy = self.dist_to_target - dx

            diffs = (
                complex(dx, dy),
                complex(-dx, dy),
                complex(dx, -dy),
                complex(-dx, -dy)
            )

            for diff in diffs:
                perimeter.add(self.coord + diff)
                perimeter.add(self.coord + complex(diff.imag, diff.real))
        return perimeter


def part2(graph: dict, target=2026) -> int:
    """
The light with ID 1 goes at coordinates 47,30.
The light with ID 2 goes at coordinates 29,59.
The light with ID 3 goes at coordinates 56,35."""

    TARGET = 2026

    nodes: list[Node] = [
        Node(id=1, coord=47+30j),
        Node(id=2, coord=29+59j),
        Node(id=3, coord=56+35j),
        Node(id=1615, coord=20+33j)
    ]

    for node in nodes:
        node.dist_to_target = bfs(graph, node.id, target)

    perimeters = [node.perimeter() for node in nodes]

    crossings = set.intersection(*perimeters)
    # boundries = set.union(*perimeters)

    # plt.plot([n.real for n in boundries], [n.imag for n in boundries], 'o')
    # plt.plot([n.real for n in crossings], [n.imag for n in crossings], 'x')
    # plt.show()

    return crossings


if __name__ == "__main__":

    graph = read_input()
    print("Part 1 example:", part1(read_example()))
    print("Part 1:", part1(graph))
    # print("Part 2 example:", part2(read_example()))

    # for k in graph.keys():
    #     result = part2(graph, k)
    #     if len(result) == 1:
    #         print(k, result)
    #         break
    print("Part 2:", part2(graph, 2026))
