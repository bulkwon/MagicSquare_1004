# /tdd-red — validate_lines RED 단계

`validate_lines` Entity에 대한 **RED(Ask)** 전용 Command.  
`tests/`만 수정하고 pytest **의도적 FAIL**을 만든다.

---

## Phase 선언 (필수)

- 응답 **첫 줄**: `[Phase: RED]`
- 브랜치: `red` (또는 `staging` → `red` 체크아웃 후 작업)
- SSOT: `docs/PRD.md` §5·§6, `.cursorrules`

---

## RED 절차 — AAA

각 테스트 함수는 **Arrange → Act → Assert** 순서로 작성한다.

| 단계 | 내용 |
|------|------|
| **Arrange** | 4×4 `grid` 준비 (0=빈칸, 1~16=채운 칸). Mom Test·SC-ID를 주석으로 표기 |
| **Act** | `result = validate_lines(grid)` |
| **Assert** | `result["status"]`, `result["failed_lines"]`를 PRD 계약대로 검증 |

### 성공 기준 ↔ 테스트 매핑

| SC-ID | Arrange 요약 | Assert |
|-------|--------------|--------|
| SC-1 | 16칸 완성, 10선 합 34 | `status == "pass"`, `failed_lines == []` |
| SC-2 | 16칸 완성, D1(또는 특정 줄) 합 ≠ 34 | `status == "fail"`, `"D1" in failed_lines` |
| SC-3 | 빈칸(`0`) 1칸 이상 | `status == "incomplete"`, `failed_lines == []` |

---

## pytest 예시 (`tests/test_validate_lines.py`)

```python
from validate_lines import validate_lines

# SC-3: 빈칸 존재 → incomplete
def test_incomplete_when_blank_exists():
    # Arrange
    grid = [
        [16, 2, 3, 13],
        [5, 11, 10, 8],
        [9, 7, 0, 12],
        [4, 14, 15, 6],
    ]
    # Act
    result = validate_lines(grid)
    # Assert
    assert result["status"] == "incomplete"
    assert result["failed_lines"] == []

# T-VAL-02 / SC-2: 행·열 OK, D1 NG → fail + 줄 ID
def test_fail_includes_d1_when_main_diagonal_wrong():
    # Arrange — D1 합 ≠ 34 (Mom Test 대각선 누락 재현)
    grid = [
        [16, 2, 3, 13],
        [5, 11, 10, 8],
        [9, 7, 6, 12],
        [4, 14, 15, 1],
    ]
    # Act
    result = validate_lines(grid)
    # Assert
    assert result["status"] == "fail"
    assert "D1" in result["failed_lines"]

# SC-1: 16칸 완성 + 10선 모두 34 → pass
def test_pass_when_all_ten_lines_sum_to_magic_constant():
    # Arrange — 유효 4×4 마방진
    grid = [
        [16, 2, 3, 13],
        [5, 11, 10, 8],
        [9, 7, 6, 12],
        [4, 14, 15, 1],
    ]
    # Act
    result = validate_lines(grid)
    # Assert
    assert result["status"] == "pass"
    assert result["failed_lines"] == []
```

> 위 예시 격자는 RED 시 **실제 합·기대를 PRD(MAGIC_CONSTANT=34)에 맞게 조정**할 것.  
> 핵심은 assert 형태와 SC 매핑이다.

### 실행

```bash
python -m pytest tests/ -v
```

**기대 결과:** `FAILED` 또는 `ERROR` (구현 없음·`...` 본문) — **의도적 RED**.

---

## 금지 (RED)

| 금지 | 이유 |
|------|------|
| `src/` **수정·생성** (본문·시그니처·상수 구현 포함) | GREEN까지 구현 연기 |
| `assert` **완화** (`==` → `in` 축소, 조건 삭제 등) | 요구사항 훼손 |
| `@pytest.mark.skip`, `xfail`, 테스트 **삭제** | RED 우회 |
| `PASS`/`FAIL` 문자열만 검증 | API 계약 위반 |
| 줄 ID 임의 표기 (`main_diagonal`, `row_2` 등) | PRD §4.3 위반 |

---

## 보고 형식 (RED 완료 시)

```markdown
[Phase: RED]

## RED 보고 — validate_lines

| 항목 | 내용 |
|------|------|
| 브랜치 | red |
| 수정 파일 | tests/test_validate_lines.py (만) |
| 추가 테스트 | test_... (SC-ID / T-VAL-XX) |

### pytest 결과
- 명령: `python -m pytest tests/ -v`
- 결과: N failed, M passed (의도적 FAIL ✓)
- 대표 실패: `test_...` — AssertionError / ...

### SC 추적
| SC-ID | 테스트 함수 | RED 상태 |
|-------|-------------|----------|
| SC-1 | test_... | FAIL |
| SC-2 | test_... | FAIL |
| SC-3 | test_... | FAIL |

### 다음 단계
GREEN: `src/validate_lines.py` 최소 구현 (`/tdd-green` 또는 Agent)
```

---

## 작업 지시 (Agent에게)

1. `[Phase: RED]` 선언
2. `tests/test_validate_lines.py`에 AAA 형식 RED 테스트 추가 (SC-1~3 최소 1개씩 권장)
3. `src/`는 **건드리지 않음**
4. `python -m pytest tests/ -v` 실행 후 위 보고 형식으로 결과 제출
