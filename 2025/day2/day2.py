# Advent of Code 2025, Day 2: https://adventofcode.com/2025/day/2

import math
from pathlib import Path

input_path = Path(__file__).parent / "input.txt"

ranges = []
for range_text in input_path.read_text().strip().split(","):
    start, end = range_text.split("-")
    start = int(start)
    end = int(end)
    ranges.append((start, end))


def invalid_ids_in_range(start, end):
    invalid_ids = []

    for num_digits in range(len(str(start)), len(str(end)) + 1):
        if num_digits % 2 != 0:
            continue

        multiplier = 10 ** (num_digits // 2) + 1

        lowest_id = max(start, 10 ** (num_digits - 1))
        highest_id = min(end, 10**num_digits - 1)

        lowest_half = math.ceil(lowest_id / multiplier)
        highest_half = math.floor(highest_id / multiplier)

        for half in range(lowest_half, highest_half + 1):
            invalid_ids.append(half * multiplier)

    return invalid_ids


def sum_invalid_ids():
    total = 0
    for start, end in ranges:
        total += sum(invalid_ids_in_range(start, end))
    return total


print(sum_invalid_ids())
