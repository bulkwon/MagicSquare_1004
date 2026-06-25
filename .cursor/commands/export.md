# /export — 세션 보고서 + Transcript Export

이번 대화를 정리해 **두 폴더에 저장**한다.  
Agent 모드에서 실행한다. (파일 생성 필요 — Ask 모드 사용 금지)

---

## 호출

```
/export
```

선택: 세션 맥락을 한 줄로 덧붙인다.

```
/export
TDD RED 단계 — validate_lines T2 R2·C2 fail 테스트 추가 세션
```

> 파일명 `export.md` → 채팅에서 **`/export`** 로 실행된다.

---

## 번호 규칙

1. `Report/`와 `Prompting/`에 있는 기존 `NN.*` 파일을 확인한다.
2. **양쪽 중 가장 큰 번호 + 1**을 다음 번호로 쓴다. (예: `04`까지 있으면 → `05`)
3. 번호는 **2자리** (`01`, `02`, … `05`).
4. `Prompting/` 폴더가 없으면 생성한다.

### 파일명 패턴

| 종류 | 패턴 | 예시 |
|------|------|------|
| 보고서 | `Report/NN.REPORT.md` | `02.REPORT.md` |
| Transcript | `Prompting/NN.Export-Transcript.md` | `02.Export-Transcript.md` |

> `01.XXX`에서 `XXX`는 파일 종류(`REPORT`, `Export-Transcript`). 번호는 세션마다 1씩 증가.

---

## 생성 파일 (반드시 2개)

| 파일 | 설명 |
|------|------|
| `Report/NN.REPORT.md` | 세션 요약 보고서 |
| `Prompting/NN.Export-Transcript.md` | 대화 전문 Export |

---

## 보고서 형식 (`Report/NN.REPORT.md`)

- 제목: `# MagicSquare_1004 — {세션 주제}`
- 상단 메타 표: 프로젝트, 단계, 보고서 생성일, 목적
- 섹션:
  1. **요약**
  2. **핵심 결정·산출물**
  3. **다음 단계**
- 관련 Transcript 링크: `Prompting/NN.Export-Transcript.md`
- 마지막 줄: `*본 문서는 Report/NN.REPORT.md — {한 줄 설명}입니다.*`

### 보고서 메타 표 예시

| 항목 | 내용 |
|------|------|
| 프로젝트 | MagicSquare_1004 |
| 단계 | 세션 3 — … |
| 보고서 생성일 | YYYY-MM-DD |
| 목적 | … |

---

## Transcript 형식 (`Prompting/NN.Export-Transcript.md`)

- 제목: `# MagicSquare_1004 — Export Transcript`
- 부제: `_Exported on {오늘 날짜} from Cursor_`
- **User** / **Cursor** 턴별로 대화 재구성 (**요약이 아닌 전문**)
- 마지막에 **이번 세션에서 생성·수정된 파일** 목록 표
- 관련 보고서 링크: `Report/NN.REPORT.md`
- 마지막 줄: `*본 문서는 Prompting/NN.Export-Transcript.md — {한 줄 설명}입니다.*`

---

## 절차 (Agent)

1. `Report/`, `Prompting/`에서 기존 `NN.*` 목록을 확인하고 **다음 번호 NN**을 결정한다.
2. 사용자가 `/export` 뒤에 준 **세션 주제 한 줄**이 있으면 제목·요약에 반영한다. 없으면 대화 내용에서 주제를 추론한다.
3. 위 형식으로 **두 파일을 직접 생성**한다.
4. 보고서 ↔ Transcript **상호 링크**를 넣는다.
5. 완료 후 아래 형식으로 보고한다.

### 완료 보고 형식

```markdown
## /export 완료

| 항목 | 내용 |
|------|------|
| 번호 | NN |
| 보고서 | Report/NN.REPORT.md |
| Transcript | Prompting/NN.Export-Transcript.md |
| 한 줄 요약 | … |
```

---

## 금지

| 금지 | 이유 |
|------|------|
| 기존 `01`~`NN` 파일 **덮어쓰기** | 세션 이력 보존 |
| 번호 없이 저장 (`REPORT.md` 단독명) | 추적성 깨짐 |
| 보고서만 만들고 Transcript 생략 (또는 그 반대) | C2C 쌍 필수 |
| 대화 **요약만** 넣고 Transcript 전문 생략 | Export 목적 위반 |

---

## 참고 — 기존 산출물

- Mom Test 문제 정의: `Report/01.MagicSquare_ProblemDefinition_Report.md` (번호 체계 상이 — 세션 Export는 `NN.REPORT.md` 사용)
- 이전 수동 프롬프트: *「Report 폴더에 보고서, Prompting에 Transcript, 01. 번호 붙여서」* → `/export`로 고정

---

## 작업 지시 (Agent에게)

1. Agent 모드로 `Report/`, `Prompting/` 스캔 → 다음 `NN` 결정
2. `Report/NN.REPORT.md` + `Prompting/NN.Export-Transcript.md` 생성
3. 상호 링크·식별 문구·생성 파일 표 포함
4. 완료 보고 출력
