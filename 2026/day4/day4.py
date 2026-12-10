# Advent of Code 2026, Day 4: https://adventofcode.com/2026/day/4

from pathlib import Path

day_directory = Path(__file__).parent
input_path = day_directory / "input.txt"
example_path = day_directory / "example.txt"

input_barcodes = input_path.read_text().splitlines()
example_barcodes = example_path.read_text().splitlines()


def is_valid_instruction(barcode, num_instructions):
    for instruction in range(num_instructions):
        seen_colors = set(barcode[instruction::num_instructions]) - {"?"}
        if len(seen_colors) > 1:
            return False
    return True


def min_instructions(barcode):
    for num_instructions in range(1, len(barcode) + 1):
        if is_valid_instruction(barcode, num_instructions):
            return num_instructions
    return len(barcode)


def print_barcodes(barcodes):
    total_instructions = 0
    for barcode in barcodes:
        total_instructions += min_instructions(barcode)
    return total_instructions


assert print_barcodes(example_barcodes) == 16
print(f"Total Instructions to Print All Barcodes: {print_barcodes(input_barcodes)}")

combined_example_path = day_directory / "example2.txt"
example_barcodes_combined = "".join(combined_example_path.read_text().splitlines())
input_barcodes_combined = "".join(input_barcodes)
assert min_instructions(example_barcodes_combined) == 16
print(
    f"Total Instructions to Print All Combined Barcodes: {min_instructions(input_barcodes_combined)}"
)
