from constants import BLANK_CELL


def find_blank_coords(grid: list[list[int]]) -> list[tuple[int, int]]:
    """Return 1-indexed (row, col) of blank cells, row-major order."""
    coords: list[tuple[int, int]] = []
    for row in range(len(grid)):
        for col in range(len(grid[row])):
            if grid[row][col] == BLANK_CELL:
                coords.append((row + 1, col + 1))
    return coords
