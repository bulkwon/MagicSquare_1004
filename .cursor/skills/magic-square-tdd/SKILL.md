---
name: magic-square-tdd
description: >-
  Guides MagicSquare_1004 Dual-Track TDD (ARRR: Ask=RED, Respond=GREEN,
  Refine=REFACTOR) per .cursorrules and docs/PRD.md. Use when Phase is
  red, green, or refactor; when running Commands /red-test-plan,
  /red-skeleton, /green-minimal, /golden-master, /refactor-smell,
  /refactor-safe; or when the user mentions TDD, RED, GREEN, REFACTOR,
  Dual-Track, C2C, pytest.fail, validate_lines, or MagicSquare pytest harness.
disable-model-invocation: true
---

# MagicSquare TDD Skill

**SSOT:** `.cursorrules`, `docs/PRD.md`, `Report/01.MagicSquare_ProblemDefinition_Report.md`  
**Commands:** `.cursor/commands/*.md` — Command 실행 시 본 Skill과 함께 적용.

---

## 1. ARRR ↔ TDD 매핑

| ARRR | TDD | Agent 역할 | 산출물 |
|------|-----|------------|--------|
| **Ask** | **RED** | 실패 테스트·설계만 | `tests/` 수정, `pytest` FAIL 기대 |
| **Respond** | **GREEN** | 최소 구현 | `src/` 최소 추가, 대상 Test ID PASS |
| **Refine** | **REFACTOR** | 동작 동일 정리 | `src/`·`tests/` 구조화, 전체 PASS 유지 |
| **Repeat** | 다음 사이클 | 문서·다음 RED | `Report/`, PRD 갱신 |

사이클: **RED → GREEN → (Golden Master) → REFACTOR** — 단계 건너뛰기 금지.

---

## 2. Phase 선언 (응답 첫 줄)

TDD·Command 작업 시 **응답 첫 줄**에 선언한다. 한국어 본문은 그 다음.

```
Phase: red | Layer: entity | Track: Logic
```

| 필드 | RED 기본 | GREEN 기본 | REFACTOR 기본 |
|------|----------|------------|---------------|
| `Phase` | `red` | `green` | `refactor` |
| `Layer` | `entity` | `entity` | `entity` |
| `Track` | `Logic` | `Logic` | `Logic` |

Track A(Boundary/UI): `Layer: boundary | Track: UI`  
`.cursorrules`의 `[Phase: RED]` 형식 대신 **위 파이프 형식**을 Command·Skill 기준으로 사용.

---

## 3. C2C Rule 1~3 요약

**C2C:** Mom Test → PRD → 테스트 → `validate_lines` (추적성 단절 금지)

| Rule | 내용 | 출처 |
|------|------|------|
| **Rule1** | PRD 기능 요구 **인용** (§5 계약, §6 SC-ID) | `/red-test-plan` 블록 1 |
| **Rule2** | 이번 RED 묶음 **To-Do 1개** (단일 목표) | 동일 |
| **Rule3** | Test ID별 **Given / When / Then** | 동일 |

설계표(`/red-test-plan`) 없이 `tests/`·`src/` 작성 금지.

---

## 4. RED 절대 금지

| 금지 | 이유 |
|------|------|
| `src/` **본문 구현**·시그니처 완성 | GREEN 책임 |
| `@pytest.mark.skip`, `xfail` | RED 우회 |
| **assert 완화**·테스트 삭제 | 요구사항 훼손 |
| GREEN / REFACTOR 작업 | Phase 혼입 |
| **Logic Track Domain Mock** | Entity는 실제 `validate_lines`·도메인 호출 |
| Entity에서 **E001~E005** emit | Boundary 책임 |
| `validate_lines`에 솔버·GUI | PRD §5.5, §7 |

### RED 허용

| 허용 | 비고 |
|------|------|
| `tests/**/*.py` 스켈레톤·AAA | `/red-skeleton`, `/tdd-red` |
| `pytest.fail("RED: …")` | GREEN 전 Then 자리 표시 |
| `src/constants.py` **상수만** | 구현 아님 — SSOT 골격 |
| `tests/conftest.py` 픽스처 | 로직·assert 없음 |

---

## 5. GREEN 원칙

| 원칙 | 내용 |
|------|------|
| **1커밋 = 1 RED 묶음** | 한 번에 하나의 Test ID 묶음만 통과 |
| **최소 구현 (YAGNI)** | 이번 FAIL 해결에 필요한 코드만 |
| **pytest.fail 제거** | Then을 **assert 본문**으로 교체 (PRD Then 그대로) |
| **constants SSOT** | `34`/`16`/`4` 리터럴 산재 금지 → `src/constants.py` |
| **ECB** | entity → boundary import 금지; E001~E005 Entity 금지 |
| **REFACTOR 금지** | 구조 추출은 `/refactor-safe` |

```python
from constants import MAGIC_CONSTANT, GRID_SIZE, CELL_COUNT, BLANK_CELL
```

---

## 6. REFACTOR 원칙

| 원칙 | 내용 |
|------|------|
| **전제** | `python -m pytest tests/ -v` **전부 PASS** |
| **동작 불변** | API·dict·`int[6]`·좌표·직렬화 계약 유지 |
| **기능·버그 수정 금지** | 별도 GREEN |
| **Change Budget** | 파일 ≤3 · 클래스 ≤1 · 메서드 ≤3 |
| **Golden 유지** | `UPDATE_GOLDEN` 없이 matched; diff 시 비의도→롤백 |
| **스멜 1개** | `/refactor-smell` 표에서 선택한 1건만 |

---

## 7. Track A (UI) vs Track B (Logic)

| 항목 | Track A — Boundary · UI | Track B — Entity · Logic |
|------|-------------------------|--------------------------|
| **Layer** | `boundary` | `entity` |
| **Track** | `UI` | `Logic` |
| **대상** | `InputHandler`, 표시·입력 경계 | `validate_lines`, `find_blank_coords` 등 |
| **테스트 경로** | `tests/boundary/` | `tests/`, `tests/entity/` |
| **Test ID** | `U-*` | `SC-*`, `T-*`, `D-*` |
| **에러 코드** | E003 등 **허용** | **금지** — `dict` status만 |
| **Domain Mock** | Boundary에서 **허용** (후속) | Entity에서 **금지** |
| **import** | boundary → entity OK | entity → boundary **금지** |
| **세션 3 SSOT** | 범위 외 (후속) | `src/validate_lines.py` |

---

## 8. Command 체인

```
/red-test-plan    → ③ C2C 설계표·플랜 (파일 생성 없음)
/red-skeleton     → ④ pytest.fail 스켈레톤 (tests/ only)
/tdd-red          → AAA 실패 테스트 본문 (tests/ only)
/green-minimal    → Respond=GREEN 최소 구현
/golden-master    → Approval Test·golden matched
/refactor-smell   → ⑦ 스멜 탐지 (수정 없음)
/refactor-safe    → ⑧ 스멜 1개 Safe Refactor
/export           → Repeat·문서화 (선택)
```

| Command | Phase | 수정 범위 |
|---------|-------|-----------|
| `/red-test-plan` | red | 없음 (채팅만) |
| `/red-skeleton` | red | `tests/`, `constants` 상수만 |
| `/green-minimal` | green | `src/` + `tests/` assert |
| `/golden-master` | green | `tests/golden/`, `_approval.py` |
| `/refactor-smell` | refactor | 없음 |
| `/refactor-safe` | refactor | Budget 내 `src/`·`tests/` |

---

## 9. pytest 명령 패턴

프로젝트 루트에서 실행. Windows: `py -m pytest` 또는 `python -m pytest`.

```bash
# 전체 회귀 (RED/GREEN/REFACTOR 공통)
python -m pytest tests/ -v

# 단일 Test ID
python -m pytest tests/test_validate_lines.py::test_fail_includes_r2_and_c2_when_cell_2_2_changed_from_6_to_7 -v

# Entity Track B
python -m pytest tests/entity/test_d_loc_01.py -v

# Golden (UPDATE_GOLDEN 없이 matched 확인)
python -m pytest tests/entity/test_d_sol_01.py::test_d_sol_01_step_a_success -v
```

| Phase | 기대 결과 |
|-------|-----------|
| RED | 대상 Test ID **FAIL** (`pytest.fail` / `AssertionError` / `TypeError`) |
| GREEN | 대상 **PASS**; 다른 RED 묶음 FAIL 가능 |
| REFACTOR | **전부 PASS** + golden matched |

Golden 재생성 (의도적 변경 + ISS 문서화 후만):

```powershell
$env:UPDATE_GOLDEN="1"; python -m pytest tests/entity/test_d_sol_01.py::test_d_sol_01_step_a_success -v
```

---

## 10. 완료 보고 형식

### RED (`/red-test-plan`)

4블록: C2C Rule1~3 · Track 표 · 테스트 플랜 · ECB·Mock 점검  
마지막 줄: `/red-skeleton 으로 넘길 준비됐다`

### RED (`/red-skeleton`)

- 생성·수정 파일 목록
- `pytest` FAIL 확인 (대상 Test ID)
- 다음: `/green-minimal` 또는 `/tdd-red`

### GREEN (`/green-minimal`)

```markdown
Phase: green | Layer: entity | Track: Logic

## GREEN 보고 — {Test ID / RED 묶음}

| 항목 | 내용 |
|------|------|
| PASS Test ID | D-LOC-01 |
| 변경 파일 | `src/find_blank_coords.py`, `tests/entity/test_d_loc_01.py` |

### pytest
- 대상: **PASS**
- 회귀: `python -m pytest tests/ -v` → N passed, M failed (기대)
```

### REFACTOR (`/refactor-safe`)

```markdown
Phase: refactor | Layer: entity | Track: Logic

## Safe Refactor 보고 — {후보 #}

| 항목 | 내용 |
|------|------|
| 대상 스멜 | P1-2 Duplicated Code |
| Budget | 파일 N · 클래스 0 · 메서드 M |

### 변경 요약
- (bullet)

### pytest
`python -m pytest tests/ -v` → **전부 PASS**

### golden matched
| golden_id | matched |
|-----------|---------|
| d-sol-01 | yes |

### ISS / 롤백
- 없음
```

---

## 도메인 Quick Reference

| 항목 | 값 |
|------|-----|
| 격자 | 4×4 `list[list[int]]` |
| 빈칸 | `0` (`BLANK_CELL`) |
| 마법상수 | `MAGIC_CONSTANT = 34` |
| 10선 ID | R1~R4, C1~C4, D1, D2 |
| `validate_lines` 반환 | `{"status": "pass"\|"fail"\|"incomplete", "failed_lines": [...]}` |
| SC-1 | pass + `[]` |
| SC-2 | fail + 줄 ID |
| SC-3 | incomplete + `[]` |

---

## Agent 체크리스트

작업 시작 전:

- [ ] Phase·Layer·Track 첫 줄 선언
- [ ] SSOT(`.cursorrules`, PRD)와 Phase 규칙 일치 확인
- [ ] RED면 `src/` 본문 미작성
- [ ] GREEN면 1 RED 묶음만·constants SSOT
- [ ] REFACTOR면 pytest 전부 PASS·Budget·golden
- [ ] **git commit/push는 사용자 명시 요청 시만**
