# /red-skeleton — ARRR ④ Ask(RED) pytest.fail 스켈레톤

**ARRR A단계(RED ④)** — `/red-test-plan` 설계표를 바탕으로 **pytest.fail 스켈레톤만** `tests/`에 작성한다.  
**assert 본문·구현은 `/tdd-red`까지 연기.** `src/` 본문 구현 금지.

> **Skill:** `.cursor/skills/magic-square-tdd/SKILL.md` 가 있으면 **자동 따름** (RED 경계·파일 구조·금지 사항).

---

## 호출

```
/red-skeleton
```

선택: 직전 `/red-test-plan`의 RED 묶음·Phase 선언을 한 줄로 덧붙인다.

```
/red-skeleton
Phase: red | Layer: entity | Track: Logic
이번 RED 묶음: D-LOC-01 (FR-LOC-01)
```

- **추가 입력 없이** 동작 시: 채팅·PRD·직전 `red-test-plan` 출력에서 Test ID·경로 자동 추출.
- SSOT: `.cursorrules`, `docs/PRD.md`, `.cursor/commands/red-test-plan.md`

> 파일명 `red-skeleton.md` → 채팅에서 **`/red-skeleton`** 으로 실행.

---

## 필수 선언 (응답 첫 줄)

```
Phase: red | Layer: entity | Track: Logic
```

| 필드 | 기본값 | 변경 시 |
|------|--------|---------|
| `Phase` | `red` | 항상 `red` |
| `Layer` | `entity` | `boundary` (Track A) |
| `Track` | `Logic` | `UI` (Track A) |

**Track A:** `Layer: boundary | Track: UI` — 스켈레톤 경로 `tests/boundary/` (설계표 U-* 기준).

---

## 입력 — red-test-plan 연계

| 항목 | 출처 |
|------|------|
| Test ID | 직전 `/red-test-plan` 블록 2·3 |
| 파일 경로 | 블록 3 테스트 플랜 |
| 함수명 | 블록 3 함수명 (예정) |
| GWT | 블록 1 Rule3 |

설계표가 없으면 **먼저 `/red-test-plan` 실행**을 안내한다.

---

## 스켈레톤 규칙

### AAA 주석 (필수)

각 테스트 함수에 **Given / When / Then** 주석을 단다.

```python
def test_...(grid_g1):
  # Given: …
  # When: …
  # Then: …
  pytest.fail("RED: {Test ID} — …")
```

### Then — 한 줄만

- **허용:** `pytest.fail("RED: {Test ID} — {기대 한 줄}")` **단 한 줄**
- **금지:** `assert` 본문, `pass`, 통과 더미, `@pytest.mark.skip`, `xfail`, `return`

### 상수 import

- `34` / `16` / `4` 리터럴을 테스트·conftest에 **직접 쓰지 않는다**.
- **픽스처·Arrange 데이터**에서만 `entity/constants.py`(또는 `src/constants.py`) import:

```python
from constants import MAGIC_CONSTANT, GRID_SIZE, CELL_COUNT
```

> `src/` **본문 구현·시그니처 완성은 금지**. `constants.py`가 없으면 **스켈레톤용 최소 상수 파일만** `src/`에 추가 가능 여부는 Skill·PRD에 따름 — 기본은 **conftest에서 import 시도, 없으면 tests 전용 `_constants.py` 금지 → Skill 또는 사용자에게 constants 골격 요청**.  
> 세션 3 현재 구조(`src/validate_lines.py` 단일)에서는 `tests/conftest.py`가 `constants` import 실패 시 **RED용 상수 stub을 tests에 두지 말고** `src/constants.py`에 `MAGIC_CONSTANT=34` 등 **상수만** 추가 (구현 아님).

### conftest — `tests/conftest.py`

| 픽스처 | 규칙 |
|--------|------|
| `grid_g1` | G1 SSOT 격자 · **0 두 칸** · **row-major** `list[list[int]]` · 값·좌표 불변 |

**G1 예시 (워크북 SSOT):**

```python
@pytest.fixture
def grid_g1():
    return [
        [16, 2, 3, 13],
        [5, 11, 10, 8],
        [9, 7, 0, 12],
        [4, 14, 15, 0],
    ]
```

- conftest는 **픽스처·import만** — 로직·assert 없음.

---

## 생성·수정 허용 범위

| 허용 | 금지 |
|------|------|
| `tests/**/*.py` 스켈레톤 추가·수정 | `src/` **본문 구현** (`validate_lines` 등) |
| `tests/conftest.py` (`grid_g1` 등) | `src/` 시그니처·로직 완성 (GREEN까지) |
| `src/constants.py` **상수 정의만** (Skill·프로젝트 허용 시) | GREEN / REFACTOR |
| 기존 스켈레톤 → `/tdd-red`용 구조 정리 | assert 본문 선행 작성 |

---

## 템플릿 예시 — `test_d_loc_01_blank_coords_row_major`

**경로:** `tests/entity/test_d_loc_01.py` (Track B · D-LOC-01)

```python
import pytest

from constants import MAGIC_CONSTANT  # noqa: F401 — Given 메타·주석용


def test_d_loc_01_blank_coords_row_major(grid_g1):
    """D-LOC-01 / FR-LOC-01 — G1 빈칸 좌표 row-major."""
    # Given: grid_g1 with two blanks (0), row-major layout
    grid = grid_g1
    # When: find_blank_coords(grid)  # GREEN 전 — 호출 없음
  # Then:
    pytest.fail("RED: D-LOC-01 — find_blank_coords(grid_g1) == [(2,3), (4,4)] (1-indexed)")
```

**경로:** `tests/test_validate_lines.py` (세션 3 · validate_lines)

```python
import pytest

from validate_lines import validate_lines


def test_sc1_pass_all_ten_lines(grid_complete_pass):
    """SC-1 — 16칸 완성 + 10선 MAGIC_CONSTANT."""
    # Given: complete grid, all line sums == MAGIC_CONSTANT
    grid = grid_complete_pass
    # When: result = validate_lines(grid)
  # Then:
    pytest.fail("RED: SC-1 — status=='pass', failed_lines==[]")
```

> 스켈레톤 단계에서는 **When에 실제 호출을 넣어도 되고 생략해도 됨**. Then은 **항상 `pytest.fail` 한 줄**.

---

## 절차 (Agent)

1. `Phase: red | Layer: … | Track: …` 선언
2. **magic-square-tdd Skill** 있으면 읽고 따름
3. 직전 `red-test-plan`·채팅에서 Test ID·경로 확정
4. `tests/conftest.py` — `grid_g1` 없으면 추가 (row-major, 0×2)
5. 설계표 Test ID마다 스켈레톤 함수 생성 (AAA 주석 + `pytest.fail` 한 줄)
6. `src/` 본문 구현 **금지**
7. `python -m pytest tests/ -v` 실행
8. 아래 **보고 형식** 출력
9. 마지막 줄: `/tdd-red 로 assert 본문 작성`

---

## 보고 형식 (완료 시)

```markdown
Phase: red | Layer: entity | Track: Logic

## RED 스켈레톤 보고

| Test ID | 결과 (한 줄) |
|---------|----------------|
| D-LOC-01 | FAIL — pytest.fail RED: D-LOC-01 — … |
| SC-1 | FAIL — … |

**변경 파일 (tests/만):**
- tests/conftest.py
- tests/entity/test_d_loc_01.py

**pytest:** `python -m pytest tests/ -v` → N failed (의도적 RED ✓)
```

---

## 금지

| 금지 | 이유 |
|------|------|
| `assert` 본문 | `/tdd-red` 담당 |
| `skip` / `xfail` / 통과 더미 | RED 우회 |
| `src/` 로직·`validate_lines` 구현 | GREEN까지 연기 |
| 설계표 없이 스켈레톤 난사 | C2C 단절 |
| `34`/`16`/`4` 리터럴 산재 | constants import 원칙 |

---

## Command 체인

```
/red-test-plan   → ③ 설계표·플랜 (파일 없음)
/red-skeleton    → ④ pytest.fail 스켈레톤 (본 Command)
/tdd-red         → ⑤ AAA assert 본문 (tests/만)
```

---

## 작업 지시 (Agent에게)

1. Skill `magic-square-tdd` **있으면 자동 따름**
2. `red-test-plan` 설계표 기준으로 `tests/` 스켈레톤만 작성
3. AAA 주석 + `pytest.fail("RED: {Test ID} — …")` 한 줄
4. `tests/conftest.py`에 `grid_g1` (0 두 개, row-major)
5. 상수는 `constants` import (픽스처 데이터만)
6. pytest 실행 후 Test ID · FAIL 한 줄 · 변경 파일 보고
7. `/tdd-red`로 넘길 준비 완료 안내
