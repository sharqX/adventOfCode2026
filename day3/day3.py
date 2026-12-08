from itertools import combinations
from pathlib import Path

input_path = Path(__file__).with_name("input.txt")
grid = input_path.read_text(encoding="utf-8").splitlines()

def count_squares(grid: list[str]) -> int:
    if not grid:
        return 0

    height, width = len(grid), len(grid[0])
    count = 0

    for row, top in enumerate(grid):
        for col, cell in enumerate(top):
            if cell != "#":
                continue

            max_size = min(height - 1 - row, width - 1 - col)
            for size in range(1, max_size + 1):
                right = col + size
                bottom = grid[row + size]
                if top[right] == bottom[col] == bottom[right] == "#":
                    count += 1

    return count


def count_all_squares(grid: list[str]) -> int:
    tree_positions = [
        (row, col)
        for row, line in enumerate(grid)
        for col, cell in enumerate(line)
        if cell == "#"
    ]
    trees = set(tree_positions)
    count = 0

    for (first_row, first_col), (second_row, second_col) in combinations(tree_positions, 2):
        col_step = second_col - first_col
        if col_step <= 0:
            continue

        row_step = second_row - first_row
        third = (first_row + col_step, first_col - row_step)
        fourth = (second_row + col_step, second_col - row_step)
        if third in trees and fourth in trees:
            count += 1

    return count


print(count_squares(grid))
print(count_all_squares(grid))
