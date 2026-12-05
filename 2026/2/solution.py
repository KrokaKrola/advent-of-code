import collections
import sys
from pathlib import Path


def parse_input(file_path: str):
    path = Path(file_path)
    if not path.exists():
        print(f"Error: {file_path} not found.")
        return None

    with open(path, "r") as f:
        return f.read().splitlines()


color_to_distance = {
    "r": 0,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5,
}


def solve_part1(data: list[str]) -> list[int]:
    results = []
    for waypoints in data:
        ans = 0
        prev_waypoint = "r"

        for waypoint in waypoints:
            distance = color_to_distance[waypoint] - color_to_distance[prev_waypoint]
            if distance <= 0:
                distance += len(color_to_distance)

            ans += distance
            prev_waypoint = waypoint

        results.append(ans)

    return results


def solve_part2(data: list[str]) -> list[int]:
    results = []

    for waypoints in data:
        ans = 0
        curr_waypoint = "r"
        colors_counter = collections.Counter(waypoints)

        for _ in range(len(waypoints)):
            best_distance = 0
            best_waypoint = curr_waypoint

            for color in colors_counter:
                if colors_counter[color] == 0:
                    continue

                distance = color_to_distance[color] - color_to_distance[curr_waypoint]
                if distance <= 0:
                    distance += len(color_to_distance)

                if distance > best_distance:
                    best_distance = distance
                    best_waypoint = color

            curr_waypoint = best_waypoint
            ans += best_distance
            colors_counter[curr_waypoint] -= 1

        results.append(ans)

    return results


if __name__ == "__main__":
    input_file = "sample.txt"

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
