from validate_lines import validate_lines


# T2 / SC-2: 완성 격자에서 (2,2)=6 → 7, R2·C2 합 35
def test_fail_includes_r2_and_c2_when_cell_2_2_changed_from_6_to_7():
    # Arrange — 유효 마방진에서 1-indexed (2,2)=[1][1]만 6→7
    grid = [
        [16, 3, 2, 13],
        [9, 7, 7, 12],
        [5, 10, 11, 8],
        [4, 15, 14, 1],
    ]
    # Act
    result = validate_lines(grid)
    # Assert
    assert result["status"] == "fail"
    assert "R2" in result["failed_lines"]
    assert "C2" in result["failed_lines"]
