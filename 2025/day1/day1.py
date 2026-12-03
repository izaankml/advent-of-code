# Advent of Code 2025, Day 1: https://adventofcode.com/2025/day/1

from pathlib import Path

input_path = Path(__file__).parent / "input.txt"

# [('L', 10), ('R', 5)]
rotations = [(line[0], int(line[1:])) for line in input_path.read_text().splitlines()]


def count_landed_at_zero(rotations):
    landed_at_zero = 0
    position = 50
    for direction, amount in rotations:
        if direction == "L":
            position -= amount % 100
        else:
            position += amount % 100

        if position < 0:
            position += 100
        elif position > 99:
            position -= 100

        if position == 0:
            landed_at_zero += 1

    return landed_at_zero


def count_passed_zero(rotations):
    passed_zero = 0
    position = 50
    
    for direction, amount in rotations:
        start_position = position
        passed_zero += amount // 100

        if direction == "L":
            position -= amount % 100
        else:
            position += amount % 100

        if position < 0:
            position += 100
            if start_position != 0:
                passed_zero += 1
        elif position > 99:
            position -= 100
            passed_zero += 1
        elif position == 0 and start_position != 0:
            passed_zero += 1

    return passed_zero


print(f"Count landed at zero: {count_landed_at_zero(rotations)}")
print(f"Count passed zero: {count_passed_zero(rotations)}")
