# Advent of Code 2025, Day 2: https://adventofcode.com/2025/day/2

from pathlib import Path

input_path = Path(__file__).parent / "input.txt"
example_path = Path(__file__).parent / "example.txt"


def parse_ranges(path):
    ranges = []
    for range_text in path.read_text().strip().split(","):
        start, end = range_text.split("-")
        start = int(start)
        end = int(end)
        ranges.append((start, end))
    return ranges


input_ranges = parse_ranges(input_path)
example_ranges = parse_ranges(example_path)


def sum_invalid_ids_in_range(start, end):
    range_total = 0

    for num_digits in range(len(str(start)), len(str(end)) + 1):
        if num_digits % 2 != 0:
            continue

        multiplier = 10 ** (num_digits // 2) + 1

        min_id = max(start, 10 ** (num_digits - 1))
        max_id = min(end, 10**num_digits - 1)

        min_half = -(-min_id // multiplier)
        max_half = max_id // multiplier

        for half in range(min_half, max_half + 1):
            range_total += half * multiplier

    return range_total


def sum_invalid_ids(id_ranges):
    total = 0
    for start, end in id_ranges:
        total += sum_invalid_ids_in_range(start, end)
    return total


assert sum_invalid_ids(example_ranges) == 1227775554
print(f"Sum of Invalid IDs (Part 1): {sum_invalid_ids(input_ranges)}")


def sum_invalid_ids_in_range_part2(start, end):
    seen_invalid_ids = set()
    range_total = 0

    min_digits = max(2, len(str(start)))

    for num_digits in range(min_digits, len(str(end)) + 1):
        min_id = max(start, 10 ** (num_digits - 1))
        max_id = min(end, 10**num_digits - 1)

        for repeat_count in range(2, num_digits + 1):
            if num_digits % repeat_count != 0:
                continue

            block_size = num_digits // repeat_count
            multiplier = (10**num_digits - 1) // (10**block_size - 1)

            min_block = -(-min_id // multiplier)
            max_block = max_id // multiplier

            for block in range(min_block, max_block + 1):
                invalid_id = block * multiplier
                if invalid_id not in seen_invalid_ids:
                    seen_invalid_ids.add(invalid_id)
                    range_total += invalid_id

    return range_total


def sum_invalid_ids_part2(id_ranges):
    total = 0
    for start, end in id_ranges:
        total += sum_invalid_ids_in_range_part2(start, end)
    return total


assert sum_invalid_ids_part2(example_ranges) == 4174379265
print(f"Sum of Invalid IDs (Part 2): {sum_invalid_ids_part2(input_ranges)}")
