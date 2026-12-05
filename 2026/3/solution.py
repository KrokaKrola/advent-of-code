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
    rows = len(data)
    cols = len(data[0])

    for i in range(rows):
        for j in range(cols):
            if data[i][j] == "#":
                for d in range(1, min(rows - i, cols - j)):
                    corners = [(i + d, j), (i, j + d), (i + d, j + d)]

                    if all(data[r][c] == "#" for r, c in corners):
                        ans += 1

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
