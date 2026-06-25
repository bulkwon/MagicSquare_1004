# MagicSquare_1004 — Product Requirements Document (PRD)

> **SSOT:** 본 문서와 `Report/01.MagicSquare_ProblemDefinition_Report.md`가 요구사항의 단일 출처이다.  
> 코드·테스트·Rule은 본 PRD와 불일치하면 안 된다.

| 항목 | 내용 |
|------|------|
| 프로젝트 | MagicSquare_1004 |
| 버전 | 0.1 (초안) |
| 세션 | 3 — 주제 선정 & 설계 |
| C2C | Mom Test → PRD → 테스트 → `validate_lines` |

---

## §1 프로젝트 개요

### 1.1 주제 (한 문장)

**사람이 10개 선의 합을 수동으로 확인하느라 시간·실수가 나는 문제를, 같은 기준으로 반복 판정할 수 있게 한다.**

### 1.2 세션 3 실행 목표

**MagicSquare_1004: 4×4 격자 10선 합(34) 판정을 `validate_lines`로 고정하고, Cursor Rule·Command·pytest로 반복 가능하게 만든다.**

### 1.3 도메인 한 줄

4×4 **부분 마방진** 격자에서 빈칸(0)을 채운 뒤, 행·열·대각 **10선**의 합이 마법상수와 일치하는지 판정한다.

---

## §2 문제 정의 (Mom Test)

> ⚠️ Mom Test 인터뷰는 **가상 페르소나 시뮬레이션** (`Report/01` 참조).

### 2.1 페르소나

프로그래밍 수업에서 4×4 부분 마방진 과제(빈칸 2개, 1~16, 합 34)를 받은 학생.

### 2.2 진짜 문제 (한 문장)

부분 마방진을 채운 뒤, 10개 선(행·열·대각)을 사람이 순서대로 확인하다가 특정 선(특히 대각)을 빠뜨리거나, 틀린 줄이 무엇인지 같은 기준으로 즉시 특정하지 못해 시간과 제출 기회를 낭비한다.

### 2.3 표면 문제 (하지 않을 정의)

- “4×4 마방진 **만드는 프로그램**을 만든다.”
- “자동 검증 **앱**이 필요하다.”

### 2.4 Mom Test 증거 3줄

1. 행·열만 확인하고 제출했으나 **대각선은 확인하지 않음**.
2. 피드백 후 대각선 재검증에 **약 15분** 추가 소요.
3. “대각선 오류”만 알려줘 **줄 ID(D1 등) 부재** — 동일 실수 **반복**.

---

## §3 R-G-I-O

| 기호 | 내용 |
|------|------|
| **R** (Role) | 4×4 부분 마방진 학습자 — 빈칸 채운 뒤 ‘맞았는지’ 확인 |
| **G** (Goal) | 10선 합 34 즉시 판정 + 실패 시 어느 줄인지 표시 |
| **I** (Input) | `grid` = 4×4 `list[list[int]]`, 각 값 0~16 (0 = 빈칸) |
| **O** (Output) | `{"status": "pass"\|"fail"\|"incomplete", "failed_lines": [str, ...]}` |

---

## §4 도메인 규칙

### 4.1 격자

- 크기: 4×4
- 빈칸: `0`
- 채운 칸: `1` ~ `16` (세션 3 Entity 범위에서는 값 범위 검증은 테스트·PRD 확장 시 추가 가능; **본 초안의 핵심은 10선 합 판정**)

### 4.2 마법상수 (SSOT)

```text
MAGIC_CONSTANT = 34
```

- 리터럴 `34`를 코드·문서에 산재시키지 않는다. **한 곳에서만 정의**하고 참조한다.

### 4.3 검증 대상 10선

| 종류 | 줄 ID | 설명 |
|------|-------|------|
| 행 | R1, R2, R3, R4 | 1~4행 |
| 열 | C1, C2, C3, C4 | 1~4열 |
| 대각 | D1 | 주대각 (↘, 좌상→우하) |
| 대각 | D2 | 반대각 (↙, 우상→좌하) |

```
        c1   c2   c3   c4
  r1 [  .    .    .    . ]    행: R1 R2 R3 R4
  r2 [  .    .    .    . ]    열: C1 C2 C3 C4
  r3 [  .    .    .    . ]    대각: D1(↘) D2(↙)
  r4 [  .    .    .    . ]
```

**다른 줄 ID 표기 금지** (예: `main_diagonal`, `row_2`).

---

## §5 API 계약 — `validate_lines`

### 5.1 시그니처

```python
def validate_lines(grid: list[list[int]]) -> dict:
    ...
```

### 5.2 입력

| 항목 | 규칙 |
|------|------|
| `grid` | 4×4 `list[list[int]]` |
| 값 | `0` (빈칸) 또는 `1`~`16` |

### 5.3 출력

```python
{
    "status": "pass" | "fail" | "incomplete",
    "failed_lines": [str, ...]  # 줄 ID: R1~R4, C1~C4, D1, D2
}
```

### 5.4 판정 규칙

| 조건 | `status` | `failed_lines` |
|------|----------|----------------|
| 빈칸(`0`)이 **하나라도** 있음 | `incomplete` | `[]` |
| 16칸 완성 + 10선 **모두** 합 = `MAGIC_CONSTANT` | `pass` | `[]` |
| 16칸 완성 + 합 ≠ `MAGIC_CONSTANT`인 줄 존재 | `fail` | 해당 줄 ID 목록 |

### 5.5 금지

- `PASS` / `FAIL` 문자열만 반환 (`failed_lines`·`status` 없음)
- SSOT와 다른 줄 ID 표기
- 솔버(빈칸 자동 채우기)·GUI 동작을 본 함수에 포함

---

## §6 성공 기준 & 테스트 추적

| ID | 기준 | Mom Test 연결 | 검증 |
|----|------|---------------|------|
| SC-1 | 16칸 완성 + 10선 모두 34 → `pass` | 대각선 누락 착각 방지 | `status=="pass"`, `failed_lines==[]` |
| SC-2 | 16칸 완성 + 틀린 줄 → `fail` + 줄 ID | “대각선 오류” → **D1** 등 즉시 특정 | `status=="fail"`, `"D1" in failed_lines` 등 |
| SC-3 | 빈칸 존재 → `incomplete` | 부분 채움 조기 판정 방지 | `status=="incomplete"`, `failed_lines==[]` |

### 6.1 대표 테스트 시나리오 (Mom Test 재현)

| Test ID | 설명 | 기대 |
|---------|------|------|
| T-VAL-02 | 행·열 OK, **D1** NG | `fail`, `"D1" in failed_lines` |

---

## §7 범위 외 (Out of Scope)

세션 3에서 **구현하지 않음**:

| 항목 | 사유 |
|------|------|
| PyQt / tkinter UI | Boundary/Control 레이어 — 후속 세션 |
| 빈칸 자동 채우기 솔버 | “판정”이 아닌 “생성” 문제 |
| ECB 전체 앱 | Entity(`validate_lines`)만 세션 3 |
| LMS·채점 시스템 | Mom Test pain과 무관 |

---

## §8 SSOT · 추적성 · 참조

### 8.1 문서 계층

```
Mom Test (Report/01)
    → PRD (본 문서)
        → .cursorrules
        → tests/test_validate_lines.py
        → src/validate_lines.py
```

### 8.2 파일 위치 (세션 3)

| 산출물 | 경로 |
|--------|------|
| Entity | `src/validate_lines.py` |
| 테스트 | `tests/test_validate_lines.py` |
| 문제 정의 | `Report/01.MagicSquare_ProblemDefinition_Report.md` |
| 프롬프트 | `Prompt/01` ~ `05` |

### 8.3 TDD 사이클

- **RED:** `tests/` 만 수정, `src/` 본문 구현 금지
- **GREEN:** 테스트 통과에 필요한 최소 구현만 `src/`
- **REFACTOR:** 동작 변경 없이 정리, 테스트 Green 유지

### 8.4 변경 이력

| 버전 | 일자 | 내용 |
|------|------|------|
| 0.1 | 2026-06-25 | Mom Test 기반 초안 (세션 3 STEP 1~2) |
