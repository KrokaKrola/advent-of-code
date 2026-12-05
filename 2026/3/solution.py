import sys
from pathlib import Path


def parse_input(file_path: str):
    path = Path(file_path)
    if not path.exists():
        print(f"Error: {file_path} not found.")
        return None

    with open(path, "r") as f:
        return [list(line) for line in f.read().splitlines()]


def solve_part1(data: list[list[str]]) -> int:
    ans = 0

    for i in range(len(data)):
        for j in range(len(data[i])):
            possible_i = i
            possible_j = j

            if data[i][j] == "#":
                while possible_i + 1 < len(data) and possible_j + 1 < len(data[i]):
                    is_valid = True

                    for el in [
                        [i, j],
                        [possible_i + 1, j],
                        [i, possible_j + 1],
                        [possible_i + 1, possible_j + 1],
                    ]:
                        if data[el[0]][el[1]] != "#":
                            is_valid = False
                            break

                    if is_valid:
                        ans += 1

                    possible_j += 1
                    possible_i += 1

    return ans


def solve_part2(data: list[list[str]]) -> int:
    ans = 0
    return ans


if __name__ == "__main__":
    input_file = "input.txt"

    if len(sys.argv) > 1:
        input_file = sys.argv[1]

    script_dir = Path(__file__).parent
    input_path = script_dir / input_file

    data = parse_input(str(input_path))

    if data:
        print(f"--- Part 1 ({input_file}) ---")
        print(f"Result: {solve_part1(data)}")

        print(f"\n--- Part 2 ({input_file}) ---")
        print(f"Result: {solve_part2(data)}")
