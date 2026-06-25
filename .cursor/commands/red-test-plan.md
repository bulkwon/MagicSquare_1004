# /red-test-plan — ARRR ③ Ask(RED) C2C 설계표·테스트 플랜

**ARRR A단계(Ask = RED ③)** — `validate_lines` Dual-Track TDD용 **설계표·테스트 플랜만** 작성한다.  
코드·테스트 **파일은 생성하지 않는다**. (다음: `/red-skeleton`)

---

## 호출

```
/red-test-plan
```

- **추가 입력 없이** 동작한다.
- 세션 주제·Test ID는 **현재 채팅·PRD·기존 `tests/`** 에서 자동 추출한다.
- SSOT: `.cursorrules`, `docs/PRD.md` §5·§6, `Report/01`

> 파일명 `red-test-plan.md` → 채팅에서 **`/red-test-plan`** 으로 실행.

---

## 필수 선언 (응답 첫 줄)

```
Phase: red | Layer: entity | Track: Logic
```

| 필드 | 세션 3 기본값 | 변경 시 |
|------|---------------|---------|
| `Phase` | `red` | 항상 `red` |
| `Layer` | `entity` | Boundary 세션이면 `boundary` |
| `Track` | `Logic` | UI Track이면 `UI` |

**Track A (Boundary):** `Layer: boundary | Track: UI` 로 선언만 바꾸면 본 Command를 **재사용**한다. (표 2·4는 Boundary·UI 규칙으로 채움)

---

## 자동 추출 규칙

| 항목 | 추출 출처 |
|------|-----------|
| 세션 주제 | PRD §1.2, 채팅 맥락, `Report/02` 등 |
| FR 인용 | PRD §5 `validate_lines` 계약, §6 SC-1~3 |
| Test ID | PRD `T-VAL-*`, `SC-*`, 채팅의 `T2` 등, `tests/test_validate_lines.py` 기존 함수명 |
| 대상 함수 | `validate_lines` (`src/validate_lines.py`) |
| RED 묶음 | 이번 플랜에 포함할 Test ID 목록 (미작성 SC·신규 T* 포함) |

---

## 출력 — 반드시 4블록 (표 형식)

Agent는 **채팅 응답**에 아래 4블록을 순서대로 출력한다. 파일 저장은 하지 않는다.

---

### 블록 1 — C2C (Rule1~3)

| Rule | 내용 |
|------|------|
| **Rule1** (PRD FR 인용) | PRD 조항 + 요구 한 줄 (예: §5.4 빈칸→`incomplete`, §6 SC-2 fail+줄 ID) |
| **Rule2** (To-Do 1개) | 이번 RED 묶음에서 달성할 **단일** 작업 (예: «SC-2·T2 fail + R2/C2 줄 ID assert RED 테스트 설계») |
| **Rule3** (Test ID · GWT) | Test ID별 Given / When / Then |

**Rule3 표 템플릿:**

| Test ID | Given | When | Then |
|---------|-------|------|------|
| SC-1 | 16칸 완성, 10선 합 = MAGIC_CONSTANT | `validate_lines(grid)` | `status=="pass"`, `failed_lines==[]` |
| SC-2 / T2 | 완성 격자, (2,2) 6→7, R2·C2 합 35 | `validate_lines(grid)` | `status=="fail"`, `"R2"`·`"C2"` ∈ `failed_lines` |
| SC-3 | 빈칸(`0`) ≥1 | `validate_lines(grid)` | `status=="incomplete"`, `failed_lines==[]` |
| T-VAL-02 | 행·열 OK, D1 NG | `validate_lines(grid)` | `status=="fail"`, `"D1" in failed_lines` |

> FR 번호가 PRD에 없으면 **§5·§6 조항 + SC-ID** 로 인용한다.

---

### 블록 2 — Track B (Logic · Entity)

`Layer: entity`, `Track: Logic` 일 때 **Track B** 표를 채운다.

| Test ID | 대상 함수 | Given → Then | Invariant | Expected RED Failure |
|---------|-----------|--------------|-----------|----------------------|
| SC-1 | `validate_lines` | 완성·전선 34 → `pass`, `[]` | 10선 ID: R1~R4,C1~C4,D1,D2; MAGIC_CONSTANT=34 | `AssertionError` / `TypeError` (미구현) |
| SC-2 / T2 | `validate_lines` | (2,2) 7, R2·C2=35 → `fail`, R2·C2 ∈ failed_lines | 동일 + fail 시 줄 ID만 `failed_lines` | `AssertionError` |
| SC-3 | `validate_lines` | `0` 존재 → `incomplete`, `[]` | 빈칸 시 pass/fail 금지 | `AssertionError` |
| T-VAL-02 | `validate_lines` | D1 NG → `fail`, D1 ∈ failed_lines | Mom Test 대각선 재현 | `AssertionError` |

**Track A (Boundary · UI)** 일 때는 본 표 대신:

| Test ID | 대상 (Boundary) | Given → Then | Invariant | Expected RED Failure |
|---------|-----------------|--------------|-----------|----------------------|
| U-* | `InputHandler` 등 | grid=None → E003 등 | Boundary에서만 에러 코드 | `ModuleNotFoundError` / E003 미구현 |

---

### 블록 3 — 테스트 플랜

| 항목 | 세션 3 (validate_lines · Logic) |
|------|----------------------------------|
| **파일 경로** | `tests/test_validate_lines.py` |
| **함수명 (예정)** | `test_pass_when_all_ten_lines_sum_to_magic_constant` (SC-1), `test_fail_includes_r2_and_c2_when_cell_2_2_changed_from_6_to_7` (T2/SC-2, **기존**), `test_incomplete_when_blank_exists` (SC-3), `test_fail_includes_d1_when_main_diagonal_wrong` (T-VAL-02) |
| **conftest 픽스처** | 세션 3: 없음 (격자 Arrange를 테스트 내 인라인). 확장 시 `grid_g1` 등은 RED 플랜에만 기재, **본 Command에서 파일 생성 금지** |
| **pytest 명령** | `python -m pytest tests/ -v` |
| **RED 묶음 범위** | 이번 사이클: `{나열한 Test ID}` — `src/validate_lines` 미구현 상태에서 **전부 FAIL** 기대 |

---

### 블록 4 — ECB · Mock 점검

| 점검 | Logic Track (Entity) | Boundary Track (UI) |
|------|----------------------|---------------------|
| **ECB Layer** | **Entity** — `validate_lines` only | **Boundary** — 입력·표시 경계 |
| **Domain Mock** | **금지** — Entity 테스트에서 Domain/로직 Mock 사용 안 함 | Boundary에서 Domain Mock **허용** (후속 세션) |
| **E001~E005 emit** | **금지** — Entity는 `dict` status 반환, 에러 코드 emit 안 함 | Boundary에서 E003 등 **허용** (Track A) |
| **솔버·GUI** | `validate_lines`에 포함 **금지** (PRD §5.5, §7) | 해당 없음 |
| **import 방향** | `tests/` → `src/validate_lines` | boundary → entity import 허용, entity → boundary **금지** |

---

## 금지

| 금지 | 이유 |
|------|------|
| `tests/` · `src/` **파일 생성·수정** | 설계표만 — 구현은 `/red-skeleton`, `/tdd-red` |
| **GREEN** / **REFACTOR** 작업 | Phase는 `red` only |
| `skip` / `xfail` / assert 완화 제안 | RED 우회 |
| 설계표 없이 코드 작성 | C2C 단절 |

---

## 완료

4블록 출력 후 **마지막 줄** (정확히):

```
/red-skeleton 으로 넘길 준비됐다
```

---

## 작업 지시 (Agent에게)

1. `Phase: red | Layer: entity | Track: Logic` 선언 (채팅·PRD에서 Layer/Track 조정)
2. PRD·채팅·`tests/test_validate_lines.py` 스캔 → Test ID·RED 묶음 확정
3. **블록 1~4** 표를 채팅에 출력 (**파일 생성 없음**)
4. 마지막 줄: `/red-skeleton 으로 넘길 준비됐다`

---

## 참고 — Command 체인

```
/red-test-plan   → C2C 설계표·플랜 (본 Command)
/red-skeleton    → tests/ 골격·import (다음)
/tdd-red         → AAA 실패 테스트 본문 작성
```
