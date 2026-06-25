# MagicSquare_1004

4×4 부분 마방진 격자의 **10선(행·열·대각) 합**을 동일 기준으로 판정하는 프로젝트.  
C2C(Concept-to-Code Traceability)와 Dual-Track TDD로 `validate_lines` 계약을 코드까지 추적한다.

## 문제 (Mom Test 요약)

사람이 10개 선의 합을 수동으로 확인하다 대각선 누락·줄 특정 지연으로 시간을 낭비한다.  
→ **같은 기준으로 반복 판정**할 수 있는 `validate_lines(grid)` Entity를 만든다.

> Mom Test 인터뷰는 **가상 시뮬레이션**입니다. 상세: [`Report/01.MagicSquare_ProblemDefinition_Report.md`](Report/01.MagicSquare_ProblemDefinition_Report.md)

## SSOT

| 문서 | 역할 |
|------|------|
| [`docs/PRD.md`](docs/PRD.md) | API 계약·도메인·성공 기준 (요구사항 SSOT) |
| [`Report/01.MagicSquare_ProblemDefinition_Report.md`](Report/01.MagicSquare_ProblemDefinition_Report.md) | Mom Test 문제 정의 |
| [`Prompt/`](Prompt/) | Mom Test·세션 3 프롬프트 이력 |

## API (요약)

```python
validate_lines(grid: list[list[int]]) -> dict
# grid: 4×4, 값 0(빈칸) 또는 1~16
# return: {"status": "pass"|"fail"|"incomplete", "failed_lines": ["R1", "D1", ...]}
```

- 마법상수: **34** (`MAGIC_CONSTANT` — 코드 내 SSOT 1곳)
- 줄 ID: `R1`~`R4`, `C1`~`C4`, `D1`, `D2`

전체 계약: [`docs/PRD.md`](docs/PRD.md) §5

## 프로젝트 구조 (세션 3)

```
MagicSquare/
├── docs/
│   └── PRD.md              # 요구사항 SSOT
├── Report/
│   └── 01.MagicSquare_ProblemDefinition_Report.md
├── Prompt/                 # Mom Test 프롬프트
├── src/
│   └── validate_lines.py   # Entity (TDD GREEN 이후)
├── tests/
│   └── test_validate_lines.py
├── .cursorrules            # (예정) TDD·도메인 Rule
└── pyproject.toml          # (예정) pytest Harness
```

## 개발 환경

```bash
# 가상환경 (이미 있으면 생략)
python -m venv .venv
.venv\Scripts\activate        # Windows
# source .venv/bin/activate   # macOS/Linux

pip install pytest

# 테스트 (RED 단계: FAIL 기대)
python -m pytest tests/ -v
```

## TDD · ARRR 매핑

| ARRR | TDD | 세션 3 활동 |
|------|-----|-------------|
| Ask | RED | 실패 테스트 작성 (`tests/`만) |
| Respond | GREEN | `src/validate_lines.py` 최소 구현 |
| Refine | REFACTOR | 동작 유지 정리 |
| Repeat | 다음 사이클 | Report·PRD 갱신 |

## 세션 3에서 만드는 것

- [x] Mom Test → Report/01, Prompt/
- [x] PRD 초안 (`docs/PRD.md`)
- [ ] `.cursorrules`
- [ ] `/tdd-red` Command
- [ ] pytest Harness + RED 테스트

## 범위 외

- GUI (PyQt/tkinter)
- 빈칸 자동 채우기 솔버
- ECB 전체 앱

## 참고

- 과정 워크북: `docs/응용-D2_Cursor AI를 활용한 소프트웨어 개발 과정-프로젝트가이드.pdf`
- 저장소 예시: `MagicSquare_1004` (프로젝트명_개인번호)
