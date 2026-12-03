# Advent of Code 2025, Day 3: https://adventofcode.com/2025/day/3

from pathlib import Path

input_path = Path(__file__).parent / "input.txt"
example_path = Path(__file__).parent / "example.txt"


def parse_input(path):
    return path.read_text().strip().splitlines()


input_battery_banks = parse_input(input_path)
example_battery_banks = parse_input(example_path)


def maximum_joltage_two_batteries(battery_banks):
    total_joltage = 0
    for battery_bank in battery_banks:
        left = battery_bank[0]
        right = battery_bank[-1]
        for i in range(1, len(battery_bank) - 1):
            if battery_bank[i] > left:
                left = battery_bank[i]
                right = battery_bank[-1]
            elif battery_bank[i] > right:
                right = battery_bank[i]
        total_joltage += int(left + right)

    return total_joltage


assert maximum_joltage_two_batteries(example_battery_banks) == 357
print(
    f"Maximum Joltage (Two Batteries): {maximum_joltage_two_batteries(input_battery_banks)}"
)


def maximum_joltage_n_batteries(battery_banks, n):
    total_joltage = 0

    for battery_bank in battery_banks:
        joltages = []
        drops = len(battery_bank) - n

        for joltage in battery_bank:
            while joltages and drops > 0 and joltage > joltages[-1]:
                joltages.pop()
                drops -= 1
            joltages.append(joltage)

        max_joltage = "".join(joltages[:n])
        total_joltage += int(max_joltage)

    return total_joltage


assert maximum_joltage_n_batteries(example_battery_banks, 12) == 3121910778619
print(
    f"Maximum Joltage (Twelve Batteries): {maximum_joltage_n_batteries(input_battery_banks, 12)}"
)
