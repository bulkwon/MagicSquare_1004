from constants import BLANK_CELL, CELL_COUNT

from find_blank_coords import find_blank_coords


def solve_step_a(grid: list[list[int]]) -> list[int]:
    """Step A: smallest unused values to blanks in row-major order."""
    coords = find_blank_coords(grid)
    used = {value for row in grid for value in row if value != BLANK_CELL}
    available = sorted(n for n in range(1, CELL_COUNT + 1) if n not in used)
    (row1, col1), (row2, col2) = coords[0], coords[1]
    return [row1, col1, available[0], row2, col2, available[1]]
