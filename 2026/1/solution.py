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
    ids = {}
    max_value = 0

    for value in data:
        v = ids.get(value, 0) + 1
        ids[value] = v
        max_value = max(v, max_value)

    buckets = {}

    for k in ids.keys():
        v = buckets.get(ids[k], [])
        v.append(int(k))
        buckets[ids[k]] = v

    res_count = 0
    answer = 1

    while res_count < 3 and max_value > 0:
        v = buckets.get(max_value, [])
        for value in v:
            if res_count >= 3:
                break
            answer *= value
            res_count += 1
        max_value -= 1

    return answer


def solve_part2(data: list[str]) -> int:
    ids = {}

    for value in data:
        v = ids.get(value, 0) + 1
        ids[value] = v

    buckets = {}

    for k in ids.keys():
        v = buckets.get(ids[k], [])
        v.append(int(k))
        buckets[ids[k]] = v

    res_count = 0
    answer = 1
    min_value = 1

    while res_count < 3:
        v = buckets.get(min_value, [])
        for value in v:
            if res_count >= 3:
                break
            answer *= value
            res_count += 1
        min_value += 1

    return answer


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
