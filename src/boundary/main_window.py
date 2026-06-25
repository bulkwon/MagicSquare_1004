from __future__ import annotations

from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (
    QGridLayout,
    QGroupBox,
    QHBoxLayout,
    QLabel,
    QMainWindow,
    QMessageBox,
    QPushButton,
    QSpinBox,
    QTextEdit,
    QVBoxLayout,
    QWidget,
)

from constants import BLANK_CELL, CELL_COUNT, GRID_SIZE, MAGIC_CONSTANT
from find_blank_coords import find_blank_coords
from solve_step_a import solve_step_a
from validate_lines import validate_lines

G1_GRID = [
    [16, 2, 3, 13],
    [5, 11, 0, 8],
    [9, 7, 10, 12],
    [4, 14, 15, 0],
]

COMPLETE_SAMPLE = [
    [16, 3, 2, 13],
    [9, 6, 7, 12],
    [5, 10, 11, 8],
    [4, 15, 14, 1],
]


class MagicSquareMainWindow(QMainWindow):
    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle("MagicSquare_1004")
        self.resize(560, 520)

        self._cells: list[list[QSpinBox]] = []
        central = QWidget()
        self.setCentralWidget(central)
        root = QVBoxLayout(central)

        root.addWidget(QLabel(f"4×4 부분 마방진 — 마법상수 {MAGIC_CONSTANT} · 빈칸 = {BLANK_CELL}"))

        grid_box = QGroupBox("격자 (행·열 1~4)")
        grid_layout = QGridLayout(grid_box)
        grid_layout.addWidget(QLabel(""), 0, 0)
        for col in range(GRID_SIZE):
            grid_layout.addWidget(QLabel(f"C{col + 1}", alignment=Qt.AlignmentFlag.AlignCenter), 0, col + 1)

        for row in range(GRID_SIZE):
            row_cells: list[QSpinBox] = []
            grid_layout.addWidget(QLabel(f"R{row + 1}", alignment=Qt.AlignmentFlag.AlignCenter), row + 1, 0)
            for col in range(GRID_SIZE):
                spin = QSpinBox()
                spin.setRange(BLANK_CELL, CELL_COUNT)
                spin.setAlignment(Qt.AlignmentFlag.AlignCenter)
                spin.setMinimumWidth(52)
                grid_layout.addWidget(spin, row + 1, col + 1)
                row_cells.append(spin)
            self._cells.append(row_cells)
        root.addWidget(grid_box)

        button_row = QHBoxLayout()
        for label, handler in (
            ("G1 불러오기", self._load_g1),
            ("완성 샘플", self._load_complete_sample),
            ("빈칸 찾기", self._show_blanks),
            ("Step A 채우기", self._apply_step_a),
            ("10선 검증", self._validate),
            ("격자 비우기", self._clear_grid),
        ):
            button = QPushButton(label)
            button.clicked.connect(handler)
            button_row.addWidget(button)
        root.addLayout(button_row)

        result_box = QGroupBox("결과")
        result_layout = QVBoxLayout(result_box)
        self._result = QTextEdit()
        self._result.setReadOnly(True)
        self._result.setPlaceholderText("버튼을 눌러 Entity 함수 결과를 확인하세요.")
        result_layout.addWidget(self._result)
        root.addWidget(result_box)

        self._load_g1()

    def _read_grid(self) -> list[list[int]]:
        return [[cell.value() for cell in row] for row in self._cells]

    def _write_grid(self, grid: list[list[int]]) -> None:
        for row_idx, row in enumerate(grid):
            for col_idx, value in enumerate(row):
                self._cells[row_idx][col_idx].setValue(value)

    def _set_result(self, text: str) -> None:
        self._result.setPlainText(text)

    def _load_g1(self) -> None:
        self._write_grid(G1_GRID)
        self._set_result("G1 격자를 불러왔습니다. 빈칸: (2,3), (4,4)")

    def _load_complete_sample(self) -> None:
        self._write_grid(COMPLETE_SAMPLE)
        self._set_result("완성 마방진 샘플을 불러왔습니다. 「10선 검증」을 눌러 pass를 확인하세요.")

    def _clear_grid(self) -> None:
        self._write_grid([[BLANK_CELL] * GRID_SIZE for _ in range(GRID_SIZE)])
        self._set_result("격자를 비웠습니다.")

    def _show_blanks(self) -> None:
        grid = self._read_grid()
        coords = find_blank_coords(grid)
        self._set_result(
            "find_blank_coords(grid)\n"
            f"  → {coords}\n"
            f"  (1-index, row-major, 빈칸 {len(coords)}개)"
        )

    def _apply_step_a(self) -> None:
        grid = self._read_grid()
        coords = find_blank_coords(grid)
        if len(coords) != 2:
            QMessageBox.warning(self, "Step A", "빈칸이 정확히 2개일 때만 Step A를 적용할 수 있습니다.")
            return
        proposal = solve_step_a(grid)
        row1, col1, num1, row2, col2, num2 = proposal
        grid[row1 - 1][col1 - 1] = num1
        grid[row2 - 1][col2 - 1] = num2
        self._write_grid(grid)
        self._set_result(
            "solve_step_a(grid)\n"
            f"  → {proposal}\n"
            f"  적용: ({row1},{col1})←{num1}, ({row2},{col2})←{num2}"
        )

    def _validate(self) -> None:
        grid = self._read_grid()
        result = validate_lines(grid)
        status = result["status"]
        failed = result["failed_lines"]
        lines = [
            "validate_lines(grid)",
            f"  status: {status}",
            f"  failed_lines: {failed if failed else '[]'}",
        ]
        if status == "pass":
            lines.append("  ✓ 10선 합이 모두 마법상수와 일치합니다.")
        elif status == "incomplete":
            lines.append("  빈칸이 있어 판정을 보류합니다 (incomplete).")
        else:
            lines.append(f"  실패한 줄: {', '.join(failed)}")
        self._set_result("\n".join(lines))
