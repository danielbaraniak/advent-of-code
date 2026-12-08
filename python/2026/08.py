from itertools import cycle

input_file = "data/input_08.txt"


def read_input() -> list[str]:
    with open(input_file) as f:
        lines = [line.strip() for line in f.readlines()]

    seed = lines[0].split()[-1]
    pass_start = lines[1].split()[-1]
    pass_length = lines[2].split()[-1]

    return seed, int(pass_start), int(pass_length)


def read_example():
    example_input = """
Seed: abcde
Password start: 60
Password length: 8
"""

    lines: list[str] = [line.strip()
                        for line in example_input.strip().split("\n")]

    seed = lines[0].split()[-1]
    pass_start = lines[1].split()[-1]
    pass_length = lines[2].split()[-1]

    return seed, int(pass_start), int(pass_length)


def part1(seed: str, pass_start: int, pass_length: int) -> str:

    # seed
    # seed + 1
    # seed + 1 + 2

    # len_after_n_iterations = len(seed) + (1+n)*n/2
    pass_len_required = pass_start + pass_length
    # (pass_len_required - len(seed)) * 2 = n + n*n

    # 04232204341204322043411432204321

    # n^2 + n - (pass_len_required - len(seed)) * 2  = 0

    current_pass = seed
    last_pointer = -1
    for i in range(1000):
        new_part = current_pass[i:2*i+1]
        current_pass += new_part[::-1]
        last_pointer += i

    result = current_pass[pass_start-1: pass_start + pass_length-1]
    return result


def part2(seed: str, pass_start: int, pass_length: int) -> str:

    seed_map = {s: i for i, s in enumerate(seed)}

    current_pass = seed

    for i in range(15):
        new_part = current_pass[i:2*i+1]
        current_pass += new_part[::-1]
        mapping = "".join(str(seed_map[s]) for s in new_part[::-1])
        print(
            f"{i:>2} : {2*i+1:>3}: {mapping:>{60-i}} : {current_pass:<70}")

    print(new_part)


if __name__ == "__main__":
    area = read_input()
    print("Part 1 example:", part1(*read_example()))
    print("Part 1:", part1(*area))
    print("Part 2 example:", part2(*read_example()))
    print("Part 2:", part2(*area))
