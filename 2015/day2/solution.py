import sys
from pathlib import Path


def parse_input(file_path: str):
    path = Path(file_path)
    if not path.exists():
        print(f"Error: {file_path} not found.")
        return None

    with open(path, "r") as f:
        return f.read().splitlines()


def solve_part1(data: list[str]) -> int:
    ans = 0

    for row in data:
        length, width, height = row.split("x")
        length, width, height = int(length), int(width), int(height)

        lw, wh, hl = length * width, width * height, height * length

        min_side = min(lw, wh, hl)

        ans += 2 * lw + 2 * wh + 2 * hl + min_side

    return ans


def solve_part2(data: list[str]) -> int:
    ans = 0

    for row in data:
        length, width, height = row.split("x")
        length, width, height = int(length), int(width), int(height)

        sorted_dimensions = [length, width, height]
        sorted_dimensions.sort()

        ribbon_for_the_wrap = sorted_dimensions[0] * 2 + sorted_dimensions[1] * 2

        ribbon_for_the_bow = length * width * height

        ans += ribbon_for_the_bow + ribbon_for_the_wrap

    return ans


if __name__ == "__main__":
    input_file = "sample.txt"

    if len(sys.argv) > 1:
        input_file = sys.argv[1]

    script_dir = Path(__file__).parent
    input_path = script_dir / input_file

    data = parse_input(input_path)

    if data:
        print(f"--- Part 1 ({input_file}) ---")
        print(f"Result: {solve_part1(data)}")

        print(f"\n--- Part 2 ({input_file}) ---")
        print(f"Result: {solve_part2(data)}")
