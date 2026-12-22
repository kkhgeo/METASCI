# 공통 주의사항

## 인용 밀도 (Knowledge Sources 기준)

**단락당 인용 개수는 여기서만 정한다.** SKILL.md의 `min_citations`는 섹션 전체의
서로 다른 소스 수(기본 5)이고, 단락 단위 밀도는 아래 표를 쓴다.

- Introduction: 단락당 3-5개
- Methods: 단락당 2-3개
- Results: 고정 할당량이나 상한을 두지 않는다. 필요한 비교·설명을 뒷받침하는 문헌만
  인용한다. 배경 문헌도 해당 결과의 이해·평가에 필요한 경우에만 사용한다.
  섹션 전체 `min_citations`는 Results에 적용하지 않는다.
- Results and Discussion 통합형: 인용은 각 주장에 필요한 만큼 선택한다. Results와
  Discussion의 개수를 더하지 않으며 섹션 전체 `min_citations`도 적용하지 않는다.
- Discussion: 단락당 4-6개

## 시제 사용
| 섹션 | 시제 | 예시 |
|------|------|------|
| Introduction (선행연구) | 현재완료/과거 | "has been studied", "reported" |
| Methods | 과거 | "was collected", "were analyzed" |
| Results (내 데이터) | 과거 | "showed", "ranged" |
| Results (선행연구 비교) | 현재완료/과거 | "have reported", "documented" |
| Discussion | 현재/과거 | "suggests", "may indicate" |

## 태(Voice) 정책

섹션마다 다르다. 일괄 적용하지 않는다.

| 섹션 | 기본 태 | 이유 |
|------|---------|------|
| Methods | 수동 유지 | 행위자가 아니라 절차가 초점 ("samples were collected") |
| Abstract 방법 요약 | 수동 유지 | 압축 서술에 적합 |
| Results | **능동 권장** | "Concentrations increased with depth"가 "An increase was observed"보다 짧고 명확 |
| Discussion | **능동 권장** | 해석의 주체와 논리가 드러남 |
| Introduction | 혼용 | 선행연구 서술은 수동·현재완료가 자연스러움 |

수동태를 쓰더라도 행위자가 중요한 문장에서 행위자를 숨기지 않는다.

## Reporting verb 선택

인용 문장을 대량 생성하므로 동사가 단조로워지기 쉽다. **원저자가 실제로 한 일**에 맞춰
고르고, 연속된 인용에서 같은 동사를 반복하지 않는다.

| 원저자가 한 일 | 동사 |
|---------------|------|
| 데이터를 제시함 | reported, documented, measured, observed |
| 주장·제안함 | proposed, argued, suggested, hypothesized |
| 입증함 | demonstrated, showed, established |
| 검토·종합함 | reviewed, synthesized, compiled |

동사의 강도는 원저자의 확신 수준을 넘지 않는다. 제안한 것을 "demonstrated"로 쓰지 않는다.

## 약어

모든 섹션에서 첫 등장 시 풀어쓴다 (Abstract와 본문은 각각 독립적으로 적용).
분야 표준이 아닌 약어는 3회 미만 등장하면 아예 쓰지 않는다.

## 피해야 할 표현

- "I think", "We believe" → "This suggests", "The data indicate"
  **1인칭 자체를 피하라는 뜻이 아니다.** 걸러내는 것은 근거 대신 내놓는 자기 확신
  진술("I think")이다. 무엇을 했고 왜 그렇게 결정했는지는 1인칭으로 쓴다
  ("We selected X because…", "We interpret this as…"). 1인칭을 전면 회피하면
  Sword가 말한 "zombie prose"가 된다 —
  `../claude_writing_manual/DIAGNOSTIC-MAP.md` §D2 참조.
- "very", "really" → 구체적 수치 사용
- "proves" → "supports", "suggests"
- 비학술적 표현 → 학술적 용어로 대체
- 똑똑해 보이려는 거창한 어휘 → 평이하고 정확한 단어
- 뭉뚱그린 일반화("many studies", "it is well known") → 구체적 대상 + 인용
- 불필요한 jargon → 필요한 경우가 아니면 평이한 표현
  (단 "has been widely studied", "remains to be determined" 같은 학술 정형구는 허용)
