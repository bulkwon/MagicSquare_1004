import pytest

# G1 SSOT (D-LOC-01) — blanks at (2,3), (4,4)
@pytest.fixture
def grid_g1():
    return [
        [16, 2, 3, 13],
        [5, 11, 0, 8],
        [9, 7, 10, 12],
        [4, 14, 15, 0],
    ]


# G1 SSOT (D-SOL-01 / workbook) — blanks at (3,3), (4,4)
@pytest.fixture
def grid_g1_sol():
    return [
        [16, 2, 3, 13],
        [5, 11, 10, 8],
        [9, 7, 0, 12],
        [4, 14, 15, 0],
    ]
