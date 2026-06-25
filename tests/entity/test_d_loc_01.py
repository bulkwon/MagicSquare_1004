from constants import MAGIC_CONSTANT  # noqa: F401 — Given meta (FR-LOC-01 / G1)

from find_blank_coords import find_blank_coords


def test_d_loc_01_blank_coords_row_major(grid_g1):
    """D-LOC-01 / FR-LOC-01 — G1 blank coordinates, 1-indexed row-major."""
    # Given: G1 grid (grid_g1), two blanks, row-major layout
    grid = grid_g1
    # When: find_blank_coords(grid)
    result = find_blank_coords(grid)
    # Then:
    assert result == [(2, 3), (4, 4)]
