# Advent of Code 2026, Day 1: https://adventofcode.com/2026/day/1

from pathlib import Path

import numpy as np

container_ids = np.loadtxt(Path(__file__).parent / "input.txt", dtype=int)
unique_ids, id_counts = np.unique(container_ids, return_counts=True)


def sorted_container_ids_and_product(unique_ids, id_counts, n, most_common=True):
    sorted_container_ids = unique_ids[np.argsort(id_counts, descending=most_common)[:n]]
    sorted_product = np.prod(sorted_container_ids)
    return sorted_container_ids, sorted_product


top_3_container_ids, top_3_product = sorted_container_ids_and_product(
    unique_ids, id_counts, 3
)
bottom_3_container_ids, bottom_3_product = sorted_container_ids_and_product(
    unique_ids, id_counts, 3, most_common=False
)

print(f"Most Common 3 Container IDs: {top_3_container_ids}")
print(f"Product of Most Common 3 Container IDs: {top_3_product}")
print()
print(f"Least Common 3 Container IDs: {bottom_3_container_ids}")
print(f"Product of Least Common 3 Container IDs: {bottom_3_product}")
