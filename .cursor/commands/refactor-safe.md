# /refactor-safe — ARRR Refine ⑧ Safe Refactor (스멜 1개)

**ARRR R단계(Refine ⑧)** — `/refactor-smell` 표에서 **선택한 스멜 1개만** 안전하게 리팩터한다.  
**동작·외부 계약 불변.** 기능 추가·버그 수정은 **별도 GREEN**.

> **Skill:** `.cursor/skills/magic-square-tdd/SKILL.md` 가 있으면 **자동 따름**.

---

## 호출

```
/refactor-safe
```

**반드시** 직전 `/refactor-smell` 후보 번호·스멜 1개를 지정한다.

```
/refactor-safe
Phase: refactor | Layer: entity | Track: Logic
대상: P1-2 — solve_step_a에서 find_blank_coords 재사용 (Duplicated Code)
```

- SSOT: `.cursorrules`, `docs/PRD.md`, `/refactor-smell` 스멜 표
- 브랜치: `refactoring` (또는 `green`)

> 파일명 `refactor-safe.md` → 채팅에서 **`/refactor-safe`** 로 실행.

---

## 필수 선언 (응답 첫 줄)

```
Phase: refactor | Layer: entity | Track: Logic
```

| 필드 | 기본값 | 변경 시 |
|------|--------|---------|
| `Phase` | `refactor` | 항상 `refactor` |
| `Layer` | `entity` | `boundary` (Track A) |
| `Track` | `Logic` | `UI` |

---

## 전제

| 항목 | 조건 |
|------|------|
| `/refactor-smell` | 완료 · **대상 스멜 1개** 명시 |
| `pytest tests/ -v` | **시작 전·완료 후** 전부 PASS |
| Golden Master | `tests/golden/*.approved.txt` 존재 시 **matched** 유지 |
| 스멜 2개 이상 동시 수정 | **금지** — 후보를 나눠 실행 |

`pytest` FAIL 상태에서 시작하지 않는다. FAIL이면 `/green-minimal` 먼저.

---

## Safe Refactor 원칙 (불변)

| 항목 | 금지 (변경 불가) |
|------|------------------|
| **입출력 계약** | API 시그니처·반환 형태·의미 |
| **`validate_lines` dict** | `status` / `failed_lines` 판정 규칙 |
| **`int[6]`** | 1-index `[r1,c1,n1,r2,c2,n2]` 순서·값 |
| **좌표 목록** | 1-index `(row,col)` row-major |
| **에러 코드** | Entity에서 **E001~E005 raise/return 금지** |
| **직렬화 포맷** | GM용 `serialize_*` 출력 문자열 (의도 변경 시 ISS 절차) |
| **예외 타입·메시지** | 공개 계약으로 쓰이는 경우 |

허용: 이름 정리·추출·중복 제거·`constants` 참조·파일 이동(동작 동일).

---

## Change Budget (필수)

| 항목 | 한도 |
|------|------|
| **파일** | ≤ 3 |
| **클래스** | ≤ 1 |
| **메서드** | ≤ 3 (신규·시그니처 변경 포함) |

Budget 초과 시 **작업 분할** — 이번 턴에서는 스멜 1개만 Budget 내로.

---

## 금지

| 금지 | 이유 |
|------|------|
| **기능 추가** | 새 Test ID·새 API → RED/GREEN |
| **버그 수정** | 별도 GREEN 묶음 |
| **assert 완화**·skip·xfail·테스트 삭제 | REFACTOR 우회 |
| **golden 수동 편집**으로 matched 우회 | Approval Test 무력화 |
| **스멜 2개 이상** 한 번에 | Change Budget·회귀 추적 |
| **git commit / push** (명시 요청 없이) | `.cursorrules` |

---

## 절차 (Agent)

| 단계 | 작업 |
|------|------|
| 1 | `Phase: refactor \| Layer: … \| Track: …` + **대상 스멜 1개** 선언 |
| 2 | `python -m pytest tests/ -v` — 시작 전 PASS 확인 |
| 3 | Budget 내 **최소 diff** 리팩터 (`src/`·`tests/` — 동작 동일) |
| 4 | `python -m pytest tests/ -v` — **전부 PASS** |
| 5 | Golden **matched** 확인 (`UPDATE_GOLDEN` **없이**) |
| 6 | golden diff 처리 (아래) |
| 7 | 보고 형식 출력 |

```
스멜 1개 선택 → Budget 내 수정 → pytest PASS → golden matched → 보고
```

---

## Golden Master 검증

**완료 후 반드시 실행 (UPDATE_GOLDEN 없음):**

```bash
python -m pytest tests/ -v
```

GM이 연결된 테스트(예: `assert_matches_golden`)는 **일반 pytest**로 matched 확인.

```bash
# 예: D-SOL-01
python -m pytest tests/entity/test_d_sol_01.py::test_d_sol_01_step_a_success -v
```

### golden diff 처리

| 경우 | 조치 |
|------|------|
| **matched (diff 없음)** | 정상 완료 |
| **비의도 diff** | **롤백** — 리팩터 되돌리고 원인 분석 |
| **의도적 diff** (직렬화·포맷 계약 변경이 아닌 내부만 바뀌어야 함 — 원칙상 diff 없어야 함) | `Report/` 또는 `docs/`에 **ISS** 기록 → `UPDATE_GOLDEN=1`로 golden 재생성 |

**ISS 최소 항목:** ISS-ID · 원인 · 영향 Test ID · 재생성 명령

```powershell
$env:UPDATE_GOLDEN="1"; python -m pytest tests/entity/test_d_sol_01.py::test_d_sol_01_step_a_success -v
```

> REFACTOR 기본 목표는 **golden diff 0**. diff 발생 시 대부분 **비의도 → 롤백**.

---

## 작업 예시

### P1 — Duplicated Code (`solve_step_a` → `find_blank_coords`)

| Before | After |
|--------|-------|
| `solve_step_a` 내부 blank 순회 중복 | `find_blank_coords(grid)` 호출로 대체 |
| Budget | 파일 1 · 메서드 1 |

### P0 — Magic Number

| Before | After |
|--------|-------|
| `range(1, 17)` | `range(1, CELL_COUNT + 1)` from `constants` |
| Budget | 파일 1~2 · 메서드 0 |

---

## 보고 형식 (완료 시)

```markdown
Phase: refactor | Layer: entity | Track: Logic

## Safe Refactor 보고 — {스멜 ID / 후보 #}

| 항목 | 내용 |
|------|------|
| 대상 스멜 | P1-2 Duplicated Code |
| 위치 | `solve_step_a.py` |
| Budget | 파일 1 · 클래스 0 · 메서드 1 |

### 변경 요약
- `solve_step_a`: blank 순회 제거 → `find_blank_coords` 재사용

### pytest
`python -m pytest tests/ -v` → **N passed** (전부 PASS)

### golden matched
| golden_id | matched |
|-----------|---------|
| d-sol-01 | yes |

### ISS / 롤백
- 없음 (또는 ISS-xxx · 롤백 수행)
```

---

## Command 체인

```
/refactor-smell   → ⑦ 스멜 표 + 후보 1~3 (수정 없음)
/refactor-safe    → ⑧ 스멜 1개 Safe Refactor (본 Command)
/export           → Repeat · 문서화 (선택)
```

---

## 작업 지시 (Agent에게)

1. `/refactor-smell`에서 **고른 후보 1개**만 수행
2. `Phase: refactor | Layer: entity | Track: Logic` 선언
3. Budget·불변 원칙 준수 — **기능·버그 수정 금지**
4. 리팩터 후 `pytest tests/ -v` 전부 PASS
5. `UPDATE_GOLDEN` 없이 golden **matched** 확인
6. diff 시 의도적→ISS+재생성 / 비의도→롤백
7. 변경 요약 · pytest · golden matched 보고
8. commit은 **사용자 요청 시만**
