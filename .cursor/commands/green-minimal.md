# /green-minimal — ARRR R단계(Respond=GREEN) 최소 구현

**ARRR R단계(Respond = GREEN)** — **RED 1묶음당** 테스트를 통과시키는 **최소 구현**만 `src/`에 추가한다.  
**1커밋 = 1 RED 묶음** (커밋은 사용자 요청 시만).

> **Skill:** `.cursor/skills/magic-square-tdd/SKILL.md` 가 있으면 **자동 따름**.

---

## 호출

```
/green-minimal
```

선택: 이번 GREEN 대상 RED 묶음·Test ID를 한 줄로 덧붙인다.

```
/green-minimal
Phase: green | Layer: entity | Track: Logic
이번 RED 묶음: D-LOC-01
```

- SSOT: `.cursorrules`, `docs/PRD.md`, 직전 `/red-test-plan`·`/tdd-red`·`/red-skeleton` 출력
- 브랜치: `green` (또는 `staging` → `green`)

> 파일명 `green-minimal.md` → 채팅에서 **`/green-minimal`** 으로 실행.

---

## 필수 선언 (응답 첫 줄)

```
Phase: green | Layer: entity | Track: Logic
```

| 필드 | 기본값 | 변경 시 |
|------|--------|---------|
| `Phase` | `green` | 항상 `green` |
| `Layer` | `entity` | `boundary` (Track A GREEN) |
| `Track` | `Logic` | `UI` |

---

## 절차 (Agent)

| 단계 | 작업 |
|------|------|
| **1. RED 재확인** | 대상 Test ID의 `pytest.fail` 또는 FAIL 상태 확인. 설계표(GWT)·Invariant 재독 |
| **2. src/ 최소 구현** | **이번 RED 묶음 1개**만 통과하는 최소 코드만 추가·수정 |
| **3. tests/ 정리** | `pytest.fail` 제거 → **assert 본문**으로 교체 (PRD·설계표 Then 그대로) |
| **4. PASS 확인** | pytest 단일 테스트 → 파일 전체 → (가능하면) `tests/` 회귀 |
| **5. 보고** | PASS Test ID · 변경 파일 · 회귀 결과 |

```
RED 확인 → src/ 최소 구현 → pytest.fail 제거·assert 교체 → PASS 확인 → 보고
```

---

## 구현 원칙

### constants.py SSOT

| 규칙 | 내용 |
|------|------|
| **하드코딩·매직넘버 금지** | `34`, `16`, `4` 등 리터럴을 `src/`·`tests/`에 산재 금지 |
| **SSOT** | `src/constants.py` — `MAGIC_CONSTANT`, `GRID_SIZE`, `CELL_COUNT` 등 **한 곳에서 정의·참조** |

```python
from constants import MAGIC_CONSTANT, GRID_SIZE
```

### ECB · Entity (Logic Track)

| 규칙 | 내용 |
|------|------|
| **E001~E005** | Entity에서 **raise/return 금지** — `dict`·좌표 등 도메인 반환만 |
| **import 방향** | **entity → boundary/control import 금지** |
| **범위** | 이번 RED 묶음 통과에 **필요한 함수·메서드만** 추가 |

### 최소 구현 (YAGNI)

- 다른 Test ID를 **미리** 맞추는 일반화·솔버·GUI **금지**
- REFACTOR(구조 정리·이름 변경·추출)는 **본 Command에서 하지 않음**

---

## 금지

| 금지 | 이유 |
|------|------|
| **이번 RED 묶음 외** Test ID 동시 해결 | 1묶음 = 1 GREEN |
| **REFACTOR** | `/refactor-safe` 등 Refine 단계 |
| **assert 완화**·skip·xfail·테스트 삭제 | 요구사항 훼손 |
| **tests/에서 기대값 낮추기** | GREEN 우회 |
| **git commit / push** (explicit 요청) | `.cursorrules` |
| Entity에서 **E001~E005** | Boundary 책임 |

---

## pytest 명령 예시

**단일 테스트 (이번 RED 묶음 1건):**

```bash
python -m pytest tests/entity/test_d_loc_01.py::test_d_loc_01_blank_coords_row_major -v
```

**파일 전체:**

```bash
python -m pytest tests/entity/test_d_loc_01.py -v
```

**회귀 (권장):**

```bash
python -m pytest tests/ -v
```

> **기대:** 대상 Test ID **PASS**. 다른 RED 묶음은 아직 **FAIL**일 수 있음 (정상).

---

## 작업 예시 — D-LOC-01

**RED 묶음:** D-LOC-01 — `find_blank_coords(grid_g1) == [(2,3),(4,4)]`

| 파일 | GREEN 변경 |
|------|------------|
| `src/entity/find_blank_coords.py` (또는 프로젝트 구조에 맞는 경로) | 빈칸 `(row,col)` 1-indexed 탐색 **최소** 구현 |
| `tests/entity/test_d_loc_01.py` | `pytest.fail` → `assert find_blank_coords(grid_g1) == [(2,3), (4,4)]` |
| `src/constants.py` | 기존 SSOT 유지·참조만 |

**validate_lines 예 (SC-2 / T2):**

```bash
python -m pytest tests/test_validate_lines.py::test_fail_includes_r2_and_c2_when_cell_2_2_changed_from_6_to_7 -v
```

---

## 보고 형식 (완료 시)

```markdown
Phase: green | Layer: entity | Track: Logic

## GREEN 보고 — {RED 묶음 / Test ID}

| 항목 | 내용 |
|------|------|
| PASS Test ID | D-LOC-01 |
| RED 묶음 | D-LOC-01 (FR-LOC-01) |
| 브랜치 | green |

### 변경 파일
- src/... (최소 구현)
- tests/... (pytest.fail → assert)

### pytest
- 단일: `pytest ...::test_...` → **PASSED**
- 파일: `pytest tests/entity/test_d_loc_01.py -v` → N passed, M failed

### 회귀
- `pytest tests/ -v` → 기존 PASS 유지 / 실패 시 **즉시 수정** 후 재실행

### 다음 단계
- 다음 RED 묶음: `/tdd-red` 또는 REFACTOR: `/refactor-safe` (별도 Command)
```

**회귀 실패 시:** 원인 한 줄 → 최소 수정 → pytest 재실행까지 **같은 턴에서** 마무리.

---

## git (1커밋 = 1 RED 묶음)

- 사용자가 **명시적으로 요청**할 때만:

```bash
git add src/ tests/   # 이번 묶음 관련만
git commit -m "green: D-LOC-01 — find_blank_coords minimal pass"
```

- **1커밋에 RED 묶음 2개 이상** 넣지 않는다.

---

## Command 체인

```
/red-test-plan   → ③ 설계표
/red-skeleton    → ④ pytest.fail 스켈레톤
/tdd-red         → ⑤ assert 본문 (RED FAIL)
/green-minimal   → ⑥ 최소 구현 + PASS (본 Command)
/refactor-safe   → ⑧ REFACTOR (별도, GREEN 후)
```

---

## 작업 지시 (Agent에게)

1. `Phase: green | Layer: … | Track: …` 선언
2. 대상 RED 묶음·Test ID 1개 확정
3. RED 상태 재확인 (`pytest.fail` 또는 FAIL)
4. `src/` **최소** 구현 — `constants.py` SSOT, E001~E005·boundary import 금지
5. `tests/` — `pytest.fail` 제거, assert로 교체
6. pytest 단일 → 파일 → 회귀 실행
7. PASS 보고 (회귀 실패 시 즉시 수정)
8. commit은 **사용자 요청 시만** 안내
