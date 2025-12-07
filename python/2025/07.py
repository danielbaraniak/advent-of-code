from functools import cache

input_file = "rust/data/inputs/07.txt"
example_input = "rust/data/examples/07.txt"


def read_input(path: str) -> str:
    with open(path) as f:
        return f.read()


def parse_input(data: str) -> tuple[list[list[chr]], tuple[int, int]]:
    data = data.strip().splitlines()
    s_idx = data[0].find('S')
    data = [list(l) for l in data]
    data = [list(c) for c in zip(*data)]

    return data, (s_idx, 0)


def parse_input_2(data: str) -> list[list[int]]:
    pass


def part1(data: list[str]) -> int:
    map, s_idx = parse_input(data)

    queue = []

    queue.append(s_idx)

    split_counter = 0
    visited_splitters = set()

    while queue:
        x, y = queue.pop()
        try:
            splitter = map[x].index('^', y)
        except ValueError:
            continue

        if (x, splitter) in visited_splitters:
            continue
        else:
            visited_splitters.add((x, splitter))

        if x - 1 >= 0:
            queue.append((x-1, splitter + 1))
        if x + 1 < len(map):
            queue.append((x+1, splitter + 1))

        split_counter += 1

    return split_counter


global_map = None


@cache
def trace(start: tuple[int, int]) -> int:
    x, y = start
    try:
        splitter = global_map[x].index('^', y)
        return trace((x-1, splitter)) + trace((x+1, splitter))
    except ValueError:
        return 1


def part2(data: list[str]) -> int:
    mapa, s_idx = parse_input(data)
    global global_map
    global_map = mapa

    return trace(s_idx)


if __name__ == "__main__":
    path = example_input
    path = input_file
    data = read_input(path)

    print(part1(data))
    print(part2(data))
