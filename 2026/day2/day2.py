# Advent of Code 2026, Day 2: https://adventofcode.com/2026/day/2

from collections import Counter
from pathlib import Path

input_path = Path(__file__).parent / "input.txt"


input_program = input_path.read_text().strip()
waypoints = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
num_waypoints = len(waypoints)


def calculate_distance(program):
    position = "r"
    distance_traveled = 0

    for waypoint in program:
        distance = waypoints[waypoint] - waypoints[position]
        if distance <= 0:
            distance += num_waypoints
        distance_traveled += distance
        position = waypoint

    return distance_traveled


assert calculate_distance("roygbv") == 11
assert calculate_distance("vbgyor") == 30
assert calculate_distance("vvvvvv") == 35


def maximize_distance(program):
    waypoint_counts = Counter(program)
    max_distance = waypoint_counts["r"] * num_waypoints
    position = "r"

    for waypoint in list(waypoints.keys())[:0:-1]:
        if waypoint_counts[waypoint]:
            distance = waypoints[waypoint] - waypoints[position]
            if distance < 0:
                distance += num_waypoints
            max_distance += distance + (waypoint_counts[waypoint] - 1) * num_waypoints
            position = waypoint

    return max_distance


assert maximize_distance("rybryb") == 32
assert maximize_distance("vrvbvg") == 33
assert maximize_distance("groovyyoyo") == 55
assert maximize_distance("roygbvroygbvroygbv") == 103


print(f"Distance traveled: {calculate_distance(input_program)}")
print(f"Maximum distance traveled: {maximize_distance(input_program)}")
