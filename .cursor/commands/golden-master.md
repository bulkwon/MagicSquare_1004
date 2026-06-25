# /golden-master — Golden Master (Approval Test) 구축·검증

**GREEN PASS 직후** — 대상 Test ID의 **외부 계약 출력**을 Golden Master 파일로 고정하고 **matched** 를 검증한다.  
REFACTOR·회귀 보호의 기준선. (`/refactor-safe` 선행 조건)

> **Skill:** `.cursor/skills/magic-square-tdd/SKILL.md` 가 있으면 **자동 따름**.

---

## 호출

```
/golden-master
```

선택: 대상 Test ID·golden ID를 한 줄로 덧붙인다.

```
/golden-master
Phase: green | Layer: entity | Track: Logic
대상: D-LOC-01 (tests/entity/test_d_loc_01.py)
```

- SSOT: `.cursorrules`, `docs/PRD.md`, `/green-minimal` PASS 보고
- 브랜치: `green` 또는 `refactoring`

> 파일명 `golden-master.md` → 채팅에서 **`/golden-master`** 로 실행.

---

## 필수 선언 (응답 첫 줄)

```
Phase: green | Layer: entity | Track: Logic
```

| 필드 | 기본값 |
|------|--------|
| `Phase` | `green` (GM은 GREEN PASS 후) |
| `Layer` | `entity` |
| `Track` | `Logic` |

---

## 전제

| 항목 | 조건 |
|------|------|
| **대상 Test ID** | `pytest` **PASS** 확인됨 (`/green-minimal` 완료) |
| **구현** | `src/` 최소 구현 존재 — assert가 실제 출력을 검증 중 |
| **금지** | PASS 전 GM 생성, RED 묶음 미구현 상태 |

대상 테스트가 FAIL이면 **먼저 `/green-minimal`** 실행.

---

## 절차 (Agent)

| 단계 | 작업 |
|------|------|
| **1** | `tests/_approval.py` — `assert_matches_golden` 없으면 **생성** |
| **2** | `tests/golden/{id}.approved.txt` 경로 연결 (테스트에서 호출) |
| **3** | `UPDATE_GOLDEN=1 pytest …` 로 **기준 파일 생성** (런타임 출력 → golden) |
| **4** | `UPDATE_GOLDEN` **없이** 재실행 → **matched** 확인 |

```
PASS 확인 → _approval.py → golden 연결 → UPDATE_GOLDEN=1 생성 → matched 검증
```

---

## `tests/_approval.py` — `assert_matches_golden`

없으면 생성. 최소 계약:

```python
import os
from pathlib import Path

GOLDEN_DIR = Path(__file__).parent / "golden"


def assert_matches_golden(golden_id: str, actual: str) -> None:
    """Compare actual serialized output to tests/golden/{id}.approved.txt."""
    path = GOLDEN_DIR / f"{golden_id}.approved.txt"
    if os.environ.get("UPDATE_GOLDEN") == "1":
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(actual, encoding="utf-8")
        return
    expected = path.read_text(encoding="utf-8")
    assert actual == expected, f"golden mismatch: {golden_id}\n--- expected ---\n{expected}\n--- actual ---\n{actual}"
```

- golden 파일은 **런타임 `serialize()` 결과만**으로 생성 (`UPDATE_GOLDEN=1`)
- **수동 편집으로 diff 맞추기 금지** (통과 우회)

---

## 출력 직렬화 포맷 (고정)

테스트마다 `serialize(result) -> str` 를 **한 가지**로 고정한다.

### Entity — 좌표 목록 (D-LOC-01 등)

```
(2,3),(4,4)
```

- 1-indexed `(row,col)` · row-major · 공백 없음 · 튜플 쉼표 구분

### Entity — `validate_lines` dict

```
status=pass
failed_lines=
```

```
status=fail
failed_lines=R2,C2
```

- 줄 ID: `R1`~`R4`, `C1`~`C4`, `D1`, `D2` · 쉼표 구분 · 정렬 규칙은 구현과 테스트 **동일**하게 고정

### Entity — 솔버 `int[6]` (1-index, PRD §8.1)

```
3,3,1,4,4,6
```

- `[r1, c1, n1, r2, c2, n2]` — **1-index** · 쉼표 구분 · 공백 없음

### Boundary — 에러 코드 문자열

```
E003
```

- `E001`~`E005` (또는 PRD 계약) **문자 그대로** · 접두어·대소문자 고정

---

## golden 파일 규칙

| 항목 | 규칙 |
|------|------|
| **경로** | `tests/golden/{golden_id}.approved.txt` |
| **golden_id** | Test ID 소문자·하이픈 (예: `d-loc-01`, `sc-2-t2`) |
| **생성** | `UPDATE_GOLDEN=1` 환경에서만 write |
| **검증** | 일반 pytest — byte-exact `==` |
| **금지** | golden 파일 **수동 편집**으로 matched 우회 |
| **금지** | assert 완화·golden 삭제로 통과 |

---

## pytest 명령

**기준 파일 생성 (1회, GREEN 직후):**

```bash
# Windows PowerShell
$env:UPDATE_GOLDEN="1"; python -m pytest tests/entity/test_d_loc_01.py::test_d_loc_01_blank_coords_row_major -v

# bash
UPDATE_GOLDEN=1 python -m pytest tests/entity/test_d_loc_01.py::test_d_loc_01_blank_coords_row_major -v
```

**matched 확인 (상시·CI):**

```bash
python -m pytest tests/entity/test_d_loc_01.py::test_d_loc_01_blank_coords_row_major -v
```

**회귀 (golden 포함 전체):**

```bash
python -m pytest tests/ -v
```

---

## 테스트 연결 예시 — D-LOC-01

```python
from tests._approval import assert_matches_golden
from find_blank_coords import find_blank_coords


def _serialize_coords(coords: list[tuple[int, int]]) -> str:
    return ",".join(f"({r},{c})" for r, c in coords)


def test_d_loc_01_blank_coords_row_major(grid_g1):
    result = find_blank_coords(grid_g1)
    assert result == [(2, 3), (4, 4)]
    assert_matches_golden("d-loc-01", _serialize_coords(result))
```

---

## 금지

| 금지 | 이유 |
|------|------|
| golden **수동 편집**으로 matched 만들기 | Approval Test 무력화 |
| PASS 전 `UPDATE_GOLDEN` | 잘못된 기준 고정 |
| 직렬화 포맷 임의 변경 (REFACTOR 시) | GM diff — `/refactor-safe`에서 처리 |
| assert 제거 후 GM만 의존 | 이중 검증 약화 |
| **git commit** (명시 요청 없이) | `.cursorrules` |

---

## 보고 형식 (완료 시)

```markdown
Phase: green | Layer: entity | Track: Logic

## Golden Master 보고 — {Test ID}

| 항목 | 내용 |
|------|------|
| Test ID | D-LOC-01 |
| golden 경로 | tests/golden/d-loc-01.approved.txt |
| matched | ✅ yes / ❌ no |
| UPDATE_GOLDEN | 1회 생성 완료 / 기존 파일 재사용 |

### diff 요약 (mismatch 시)
- expected: `(2,3),(4,4)`
- actual:   `(3,3),(4,4)`
- 원인 한 줄: …

### pytest
- `UPDATE_GOLDEN=1 pytest …` → golden 생성
- `pytest …` → **matched**

### 다음 단계
- REFACTOR: `/refactor-safe` (GM matched 선행)
```

---

## Command 체인

```
/green-minimal    → GREEN PASS
/golden-master    → Approval golden + matched (본 Command)
/refactor-safe    → REFACTOR (GM 회귀 0건 확인)
```

---

## 작업 지시 (Agent에게)

1. `Phase: green | Layer: … | Track: …` 선언
2. 대상 Test ID **pytest PASS** 재확인
3. `tests/_approval.py` 확인·생성
4. `serialize()` 포맷 고정 (int[6] 1-index · 에러 코드 문자열 등)
5. 테스트에 `assert_matches_golden("{id}", serialize(...))` 연결
6. `UPDATE_GOLDEN=1 pytest …` → `tests/golden/{id}.approved.txt` 생성
7. `UPDATE_GOLDEN` 없이 **matched** 확인
8. golden 경로 · matched · diff 요약 보고
9. commit은 **사용자 요청 시만**
