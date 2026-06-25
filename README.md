# MagicSquare_1004

4×4 부분 마방진 격자의 **10선(행·열·대각) 합**을 동일 기준으로 판정하는 프로젝트.  
C2C(Concept-to-Code Traceability)와 Dual-Track TDD로 Entity 계약을 코드·테스트까지 추적한다.

## 문제 (Mom Test 요약)

사람이 10개 선의 합을 수동으로 확인하다 대각선 누락·줄 특정 지연으로 시간을 낭비한다.  
→ **같은 기준으로 반복 판정**할 수 있는 `validate_lines(grid)` Entity를 만든다.

> Mom Test 인터뷰는 **가상 시뮬레이션**입니다. 상세: [`Report/01.MagicSquare_ProblemDefinition_Report.md`](Report/01.MagicSquare_ProblemDefinition_Report.md)

## SSOT

| 문서 | 역할 |
|------|------|
| [`docs/PRD.md`](docs/PRD.md) | API 계약·도메인·성공 기준 (요구사항 SSOT) |
| [`Report/01.MagicSquare_ProblemDefinition_Report.md`](Report/01.MagicSquare_ProblemDefinition_Report.md) | Mom Test 문제 정의 |
| [`Report/02.REPORT.md`](Report/02.REPORT.md) | Harness·Rules·Command·RED T2 구성 세션 |
| [`.cursorrules`](.cursorrules) | 도메인·TDD·AI 응답 규칙 |
| [`Prompt/`](Prompt/) | Mom Test·세션 3 프롬프트 이력 |

## API (요약)

```python
validate_lines(grid: list[list[int]]) -> dict
# grid: 4×4, 값 0(빈칸) 또는 1~16
# return: {"status": "pass"|"fail"|"incomplete", "failed_lines": ["R1", "D1", ...]}
```

| Entity 함수 | 역할 |
|-------------|------|
| `validate_lines` | 10선 합 판정 (SC-1~3) |
| `find_blank_coords` | 빈칸 1-index 좌표, row-major (D-LOC-01) |
| `solve_step_a` | Step A: 빈칸 2개에 최소 미사용 숫자 채움 (D-SOL-01) |

- 마법상수: **34** (`src/constants.py` — `MAGIC_CONSTANT` SSOT)
- 줄 ID: `R1`~`R4`, `C1`~`C4`, `D1`, `D2`

전체 계약: [`docs/PRD.md`](docs/PRD.md) §5

## 프로젝트 구조

```
MagicSquare_1004/
├── docs/PRD.md
├── Report/01, 02
├── Prompt/
├── src/
│   ├── constants.py           # MAGIC_CONSTANT, GRID_SIZE, …
│   ├── validate_lines.py        # Entity — 10선 판정
│   ├── find_blank_coords.py     # Entity — 빈칸 좌표
│   ├── solve_step_a.py          # Entity — Step A 솔버
│   └── boundary/                # PyQt GUI (Track A)
│       ├── app.py
│       └── main_window.py
├── tests/
│   ├── test_validate_lines.py   # T2 / SC-2
│   ├── entity/
│   │   ├── test_d_loc_01.py     # D-LOC-01
│   │   └── test_d_sol_01.py     # D-SOL-01 + Golden Master
│   ├── conftest.py              # grid_g1, grid_g1_sol
│   ├── _approval.py
│   └── golden/d-sol-01.approved.txt
├── .cursor/
│   ├── commands/                # TDD Command 체인
│   └── skills/magic-square-tdd/
├── .cursorrules
├── pyproject.toml
├── requirements.txt
├── run_gui.py
└── scripts/install_gui_deps.ps1 # pip SSL 우회 설치
```

## 개발 환경

```bash
# 가상환경
python -m venv .venv
.venv\Scripts\activate        # Windows

# 테스트
pip install pytest
python -m pytest tests/ -v    # 현재 3 passed

# GUI (PyQt6)
pip install -r requirements.txt
# SSL 인증서 오류 시:
.\scripts\install_gui_deps.ps1
python run_gui.py
```

### GUI 기능

| 버튼 | Entity 호출 |
|------|-------------|
| G1 불러오기 / 완성 샘플 | 격자 프리셋 |
| 빈칸 찾기 | `find_blank_coords` |
| Step A 채우기 | `solve_step_a` |
| 10선 검증 | `validate_lines` |

## TDD · ARRR · Command 체인

| ARRR | TDD | Command |
|------|-----|---------|
| Ask | RED | `/red-test-plan` → `/red-skeleton` → `/tdd-red` |
| Respond | GREEN | `/green-minimal` → `/golden-master` |
| Refine | REFACTOR | `/refactor-smell` → `/refactor-safe` |
| Repeat | 문서화 | `/export` |

Skill: [`.cursor/skills/magic-square-tdd/SKILL.md`](.cursor/skills/magic-square-tdd/SKILL.md)

## 진행 상황 (2026-06-25)

### 완료

- [x] Mom Test → Report/01, Prompt/
- [x] PRD 초안 (`docs/PRD.md`)
- [x] `.cursorrules` — 도메인·API·TDD·한국어 Phase 선언
- [x] pytest Harness (`pyproject.toml`, `pythonpath`)
- [x] Cursor Commands: `tdd-red`, `red-test-plan`, `red-skeleton`, `green-minimal`, `golden-master`, `refactor-smell`, `refactor-safe`, `export`
- [x] Skill: `magic-square-tdd`
- [x] **D-LOC-01** GREEN — `find_blank_coords`, `grid_g1`
- [x] **D-SOL-01** GREEN + Golden Master — `solve_step_a`, `d-sol-01.approved.txt`
- [x] **T2 / SC-2** GREEN — `validate_lines` fail + R2·C2 줄 ID
- [x] PyQt6 GUI (`run_gui.py`, `src/boundary/`)
- [x] GitHub: `https://github.com/bulkwon/MagicSquare_1004`

### 테스트 현황

| Test ID | 파일 | 상태 |
|---------|------|------|
| D-LOC-01 | `tests/entity/test_d_loc_01.py` | PASS |
| D-SOL-01 | `tests/entity/test_d_sol_01.py` | PASS + golden matched |
| T2 / SC-2 | `tests/test_validate_lines.py` | PASS |

```text
python -m pytest tests/ -v  →  3 passed
```

### 다음 단계 (권장)

| 순서 | 작업 | Phase |
|------|------|-------|
| 1 | SC-1 (`pass`), SC-3 (`incomplete`) RED 테스트 추가 | RED |
| 2 | T-VAL-02 (D1 fail) RED | RED |
| 3 | `/refactor-smell` → `/refactor-safe` (합 계산 extract 등) | REFACTOR |
| 4 | D-LOC-01 Golden Master (선택) | GREEN |
| 5 | Boundary Track A 테스트 (`tests/boundary/`) | RED |

## 범위 외 (PRD §7)

- ECB 전체 앱·LMS 연동
- 빈칸 자동 채우기 **완전 솔버** (Step A만 구현됨)

> PyQt GUI는 데모·수동 확인용으로 추가됨. Entity 로직은 `src/`·`tests/`가 SSOT.

## 참고

- 과정 워크북: `docs/응용-D2_Cursor AI를 활용한 소프트웨어 개발 과정-프로젝트가이드.pdf`
- 브랜치: `main` | `staging` → `spec` / `red` / `green` / `refactoring` / `new_features`
