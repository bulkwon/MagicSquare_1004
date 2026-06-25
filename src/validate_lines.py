from constants import BLANK_CELL, GRID_SIZE, MAGIC_CONSTANT


def validate_lines(grid: list[list[int]]) -> dict:
    for row in grid:
        for cell in row:
            if cell == BLANK_CELL:
                return {"status": "incomplete", "failed_lines": []}

    failed_lines: list[str] = []
    for row_idx in range(GRID_SIZE):
        if sum(grid[row_idx]) != MAGIC_CONSTANT:
            failed_lines.append(f"R{row_idx + 1}")
    for col_idx in range(GRID_SIZE):
        if sum(grid[row_idx][col_idx] for row_idx in range(GRID_SIZE)) != MAGIC_CONSTANT:
            failed_lines.append(f"C{col_idx + 1}")
    if sum(grid[i][i] for i in range(GRID_SIZE)) != MAGIC_CONSTANT:
        failed_lines.append("D1")
    if sum(grid[i][GRID_SIZE - 1 - i] for i in range(GRID_SIZE)) != MAGIC_CONSTANT:
        failed_lines.append("D2")

    if failed_lines:
        return {"status": "fail", "failed_lines": failed_lines}
    return {"status": "pass", "failed_lines": []}
