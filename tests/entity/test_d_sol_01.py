from solve_step_a import solve_step_a

from _approval import assert_matches_golden, serialize_int6


def test_d_sol_01_step_a_success(grid_g1_sol):
    """D-SOL-01 — Step A: smallest unused → blanks, G1 → [3,3,1,4,4,6]."""
    # Given: workbook G1 grid (two blanks)
    grid = grid_g1_sol
    # When: solve_step_a(grid)
    result = solve_step_a(grid)
    # Then:
    assert result == [3, 3, 1, 4, 4, 6]
    assert_matches_golden("d-sol-01", serialize_int6(result))
