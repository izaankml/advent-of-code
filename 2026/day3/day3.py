# Advent of Code 2026, Day 3: https://adventofcode.com/2026/day/3

from pathlib import Path

day_directory = Path(__file__).parent
input_path = day_directory / "input.txt"


def parse_input(path):
    return path.read_text().strip().splitlines()


input_tree_map = parse_input(input_path)


def find_tree_squares(tree_map):
    squares = 0
    rows = len(tree_map)
    cols = len(tree_map[0])

    for row in range(rows - 1):
        for col in range(cols - 1):
            if tree_map[row][col] == "#":
                max_distance = min(rows - row - 1, cols - col - 1)
                for distance in range(1, max_distance + 1):
                    if (is_tree(tree_map, (row + distance, col))
                        and is_tree(tree_map, (row, col + distance))
                        and is_tree(tree_map, (row + distance, col + distance))
                    ):
                        squares += 1

    return squares


def find_rotated_tree_squares(tree_map):
    trees = [
        (row, col)
        for row in range(len(tree_map))
        for col in range(len(tree_map[row]))
        if tree_map[row][col] == "#"
    ]
    squares = 0

    # Treat each pair of trees as one side and look for the other two corners
    # one perpendicular step away from it.
    for first_index, (first_row, first_col) in enumerate(trees):
        for second_row, second_col in trees[first_index + 1 :]:
            row_step = second_row - first_row
            col_step = second_col - first_col
            # Count each square once: from its top corner, along the side heading right.
            if col_step <= 0:
                continue
            third_corner = (second_row + col_step, second_col - row_step)
            fourth_corner = (first_row + col_step, first_col - row_step)
            if is_tree(tree_map, third_corner) and is_tree(tree_map, fourth_corner):
                squares += 1

    return squares

def is_tree(tree_map, position):
    row, col = position
    if not (0 <= row < len(tree_map) and 0 <= col < len(tree_map[0])):
        return False
    return tree_map[row][col] == "#"


def check_examples(count_squares, expected_answers):
    example_failures = []
    for example_number, expected_answer in expected_answers.items():
        example_tree_map = parse_input(day_directory / f"example{example_number}.txt")
        actual_answer = count_squares(example_tree_map)
        if actual_answer != expected_answer:
            example_failures.append(
                f"{count_squares.__name__} on example{example_number}.txt: "
                f"expected {expected_answer}, got {actual_answer}",
            )

    for failure in example_failures:
        print(failure)
    assert not example_failures, (
        f"{len(example_failures)} of {len(expected_answers)} examples failed"
    )


expected_example_answers = {
    1: 1,
    2: 1,
    3: 1,
    4: 1,
    5: 2,
    6: 2,
    7: 2,
    8: 2,
    9: 5,
    10: 30,
}
expected_rotated_example_answers = {
    4: 5,
}

check_examples(find_tree_squares, expected_example_answers)
check_examples(find_rotated_tree_squares, expected_rotated_example_answers)

print(f"Squares in Tree Map: {find_tree_squares(input_tree_map)}")
print(f"Squares in Tree Map, any rotation: {find_rotated_tree_squares(input_tree_map)}")
