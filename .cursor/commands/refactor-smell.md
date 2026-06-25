# /refactor-smell — ARRR Refine ⑦ 코드 스멜 탐지 (Ask only)

**ARRR R단계(Refine ⑦)** — `src/`·`tests/` 코드 **스멜만 탐지**한다.  
**수정·commit 금지.** 다음 단계: `/refactor-safe` (후보 1개 선정 후 실행).

> **Skill:** `.cursor/skills/magic-square-tdd/SKILL.md` 가 있으면 **자동 따름**.

---

## 호출

```
/refactor-smell
```

선택: 범위·레이어 힌트를 한 줄로 덧붙인다.

```
/refactor-smell
Phase: refactor | Scope: src/ tests/ | Track: Logic+UI
```

> 파일명 `refactor-smell.md` → 채팅에서 **`/refactor-smell`** 로 실행.

---

## 필수 선언 (응답 첫 줄)

```
Phase: refactor | Scope: src/ tests/ | Track: Logic+UI
```

| 필드 | 의미 |
|------|------|
| `Phase` | `refactor` (탐지만 — 구현 변경 없음) |
| `Scope` | `src/` `tests/` (분석 대상) |
| `Track` | `Logic+UI` (Entity·Boundary 모두) |

---

## 전제 (미충족 시 **중단**)

```bash
python -m pytest tests/ -v
```

| 조건 | 조치 |
|------|------|
| **전부 PASS** | 스멜 탐지 진행 |
| **1건이라도 FAIL** | 탐지 **중단** — «pytest 전부 PASS 후 `/refactor-smell` 재실행» 안내 |
| Golden Master | mismatch 시 REFACTOR 금지 — GM·GREEN 먼저 |

---

## Change Budget (다음 `/refactor-safe` 제약)

한 번의 REFACTOR 사이클에서 **넘지 않을 한도**:

| 항목 | 한도 |
|------|------|
| **파일** | ≤ 3 |
| **클래스** | ≤ 1 |
| **메서드** | ≤ 3 |

스멜 후보 제안 시 Budget 초과 리팩터는 **P2로 분할**하거나 후속 사이클로 미룬다.

---

## 스멜 분류 표 (출력 필수)

Agent는 **채팅 응답**에 아래 열을 갖춘 표를 출력한다. **파일 저장·코드 수정 없음.**

| 우선순위 | 스멜 유형 | 위치 (파일·함수) | 근거 (1줄) | Budget 영향 |
|----------|-----------|------------------|------------|-------------|
| P0 / P1 / P2 | (아래 유형 중) | `src/...` · `tests/...` | 관찰 내용 | 파일·메서드 수 추정 |

### 스멜 유형 정의

| 유형 | 탐지 기준 (MagicSquare) |
|------|-------------------------|
| **Long Method** | 한 함수가 10선+ · 다중 책임(탐색+판정+직렬화 혼재) |
| **Duplicated Code** | 동일 blank 탐색·합 계산·격자 순회 **2곳 이상** |
| **Mysterious Name** | `r1`,`tmp`,`do_it` 등 도메인 용어·PRD ID 부재 |
| **Magic Number** | `34`/`16`/`4` 리터럴 — `constants.py` 미참조 |
| **ECB 위반** | entity→boundary import · Entity에서 E001~E005 · 솔버 in `validate_lines` |
| **Feature Envy** | 함수가 다른 모듈 데이터만 조작(합 계산이 grid 순회를 entity 밖에서 반복) |

### 우선순위 (P0 / P1 / P2)

| 등급 | 기준 | 예시 |
|------|------|------|
| **P0** | 계약·추적성·SSOT 위협 | Magic Number 산재, ECB 위반, GM 직렬화 불일치 유발 |
| **P1** | 유지보수성·중복 | Duplicated blank/sum 로직, Long Method |
| **P2** | 명명·미세 구조 | Mysterious Name, Budget 초과 대형 추출 |

---

## 절차 (Agent — 읽기 전용)

| 단계 | 작업 |
|------|------|
| 1 | `Phase: refactor \| Scope: … \| Track: …` 선언 |
| 2 | `python -m pytest tests/ -v` 실행 — **FAIL 시 중단** |
| 3 | `src/`·`tests/` 정적 분석 (import·리터럴·함수 길이·중복) |
| 4 | 스멜 표 작성 (P0/P1/P2 × 7유형) |
| 5 | `/refactor-safe` 후보 **1~3개** (Budget 준수) |
| 6 | 다음 안내 출력 |

```
pytest 전부 PASS → 스멜 표 → refactor-safe 후보 1~3 → P0 1개 선정 안내
```

---

## `/refactor-safe` 후보 (출력 1~3개)

표 하단에 후보 카드 형식:

```markdown
### refactor-safe 후보

| # | 우선순위 | 목표 (1줄) | 예상 변경 | Budget |
|---|----------|------------|-----------|--------|
| 1 | P0 | `constants.py` SSOT로 매직넘버 제거 | `src/*.py` 2파일 | 파일 2 · 메서드 0 |
| 2 | P1 | blank 순회 `find_blank_coords` 재사용 통합 | `solve_step_a.py` 1 | 파일 1 · 메서드 1 |
| 3 | P2 | `solve_step_a` 변수명 PRD 정렬 | `solve_step_a.py` 1 | 파일 1 · 메서드 1 |
```

- 후보는 **동작 변경 없음** 전제 (REFACTOR)
- Budget 초과 후보는 **분할** 제안

---

## 다음 안내 (응답 마지막)

```
P0 후보 1개를 골라 `/refactor-safe` 를 실행하세요.
예: /refactor-safe P0-1 — constants SSOT 정리 (파일≤3)
```

---

## 금지

| 금지 | 이유 |
|------|------|
| **코드·테스트·golden 수정** | 탐지만 (⑦ Ask) |
| **git commit / push** | `.cursorrules` |
| pytest FAIL 무시하고 스멜 리포트 | 전제 위반 |
| Budget 무시 대규모 리팩터 제안 | `/refactor-safe` 범위 |
| assert 완화·skip 제안 | TDD 위반 |

---

## Command 체인

```
/green-minimal     → GREEN PASS
/golden-master     → GM matched
/refactor-smell    → ⑦ 스멜 탐지 (본 Command, 수정 없음)
/refactor-safe     → ⑧ 안전 리팩터 (후보 1개)
```

---

## 작업 지시 (Agent에게)

1. `Phase: refactor | Scope: src/ tests/ | Track: Logic+UI` 선언
2. `python -m pytest tests/ -v` — **전부 PASS 아니면 중단·보고만**
3. `src/`·`tests/` 읽기 — 스멜 7유형 기준으로 표 작성
4. Change Budget 고려해 `/refactor-safe` 후보 1~3개
5. «P0 1개 골라 `/refactor-safe`» 안내
6. **어떤 파일도 수정하지 않음**
