# Citation & Verification Guide

## 1. 소스별 인용 표기

### 1.1 소스 유형 분류

본 스킬에서 다루는 소스는 **두 계층**으로 구분된다.

**My Data (본 연구)** — 인용 없이 직접 기술
- 내 그림, 표, 데이터 파일
- "Figure 1에 제시하였다", "Table 2에 요약하였다"
- 절대로 (Author, Year) 형태로 인용하지 않는다

**Knowledge Sources (선행연구)** — 반드시 인용 표기 (소스 유형과 무관하게 **동일한 APA 7 형식**)
- Knowledge 마크다운: `(Chen et al., 2024)`
- PDF 직접 읽기: `(Kim et al., 2023)`
- Web 검색: `(Park et al., 2025)`

> **소스 유형(Knowledge/PDF/Web)은 본문·References에 표기하지 않는다.**
> APA 7에서 인용 형식은 "어디서 그 문헌을 읽었는지"와 무관하게 동일하다.
> 별표(*)·단검표(†) 같은 출처 구분 기호를 본문에 붙이지 않는다.
> 소스 유형 추적이 필요하면 **내부 검증용으로만** 검증 보고서(아래 §3)의 표에 기록한다.

### 1.2 In-text Citation 형식

```
모든 소스 동일 형식 (괄호형 / 서술형):
(Chen et al., 2024)
Chen et al. (2024) reported that...
```

### 1.3 복수 인용

```
시간순 정렬:
(Clark & Fritz, 1997; Kim et al., 2023; Chen et al., 2024)

같은 저자 복수:
(Chen et al., 2023, 2024)

et al. 규칙:
- 저자 1-2명: 모두 표기 (Chen & Lee, 2024)
- 저자 3명 이상: 첫 저자 + et al. (Chen et al., 2024)
```

---

## 2. Reference List 형식 (APA 7)

### 2.1 단일 통합 목록 (소스 유형 구분 없음)

References는 소스 유형으로 나누지 않고 **저자 알파벳순 단일 목록**으로 작성한다.
(어디서 읽었는지는 References에 드러내지 않는다.)

```markdown
## References

Author, A., Author, B., & Author, C. (Year). Title of the article.
    *Journal Name*, *Volume*(Issue), pages. https://doi.org/10.xxxx/xxxxx

Kim, D., Lee, E., & Park, F. (2023). Title of the article.
    *Journal Name*, *Volume*(Issue), pages. https://doi.org/10.xxxx/xxxxx
```

**온라인 자료(웹) APA 7 형식:**
- DOI가 있으면 DOI만 쓴다 (위 저널 형식과 동일). `Retrieved from`·접근일은 **쓰지 않는다.**
- DOI가 없는 안정적 웹 문서: `Author, A. (Year). Title. *Site or Publisher*. https://example.com/article`
- **수시로 내용이 바뀌는 페이지에 한해서만** 접근일을 명시한다:
  `... Retrieved Month D, Year, from https://...`

### 2.2 필수 필드

| 필드 | 형식 | 예시 |
|------|------|------|
| Authors | Last, F. M. | Chen, A., Lee, B., & Park, C. |
| Year | (Year). | (2024). |
| Title | 문장체, 이탤릭 아님 | Title of the article. |
| Journal | *이탤릭* | *Geochimica et Cosmochimica Acta* |
| Volume | 이탤릭 | *350* |
| Pages | 숫자-숫자 | 120-135 |
| DOI | https://doi.org/... | https://doi.org/10.1016/... |

누락 필드는 `[missing: field]`로 표기한다. 절대 조작하지 않는다.

---

## 3. 검증 절차 (Phase 4)

글쓰기 완료 후 반드시 아래 다섯 점검(V1–V5)을 차례로 수행한다.

### V1: 인용-참고문헌 매칭 검증

```
작업:
1. 본문에서 모든 (Author, Year) 패턴 추출
2. References 섹션의 모든 항목 추출
3. 매칭 확인:
   ✓ 본문 인용 → References에 존재하는가?
   ✓ References 항목 → 본문에서 인용되었는가?
4. 불일치 항목 리스트 생성
```

### V2: 참고문헌 형식 검증

```
APA 7 형식 체크:
□ 저자명 형식: Last, F. M.
□ 연도 위치: (Year).
□ 저널명 이탤릭
□ DOI 형식: https://doi.org/...
□ 필수 필드 완비: Authors, Year, Title, Journal, Volume, Pages, DOI
```

### V3: Claim-Source 내용 일치 검증 (오귀속 차단)

V1과 V2는 인용이 **존재하고 형식이 맞는지**만 본다. 실재하는 논문을 그 논문이 하지 않은
주장의 근거로 다는 오귀속(misattribution)은 잡지 못한다. 이 단계가 그것을 잡는다.

```
작업:
1. 본문의 각 (주장 ← 인용) 쌍을 나열
2. 각 쌍에 대해 인용 원본의 해당 대목을 찾아 대조:
   ✓ 원본이 그 주장을 실제로 하는가?
   ✓ 범위가 유지되었는가? (표본 → 모집단으로 확대되지 않았는가)
   ✓ 확신 수준이 유지되었는가? (제안 → 입증으로 강화되지 않았는가)
3. 판정:
   - 지지됨 → 유지
   - 과장됨 → 원본이 지지하는 수준으로 문장을 약화
   - 확인 불가 → [unverified claim] 표기 후 보고
   - 원본이 반대로 말함 → 삭제하고 보고
```

**2차 인용 처리 (이 스킬의 구조적 위험):**

Loop 3이 Knowledge 마크다운에서 뽑는 Claim-Citation 쌍은 **간접 정보**다. Knowledge 파일은
"다른 논문이 이렇게 말했다"를 기록한 것이지 그 논문 자체가 아니다. 따라서 그 쌍을 그대로
본문에 옮기면 읽지 않은 문헌을 읽은 것처럼 인용하게 된다.

```
Knowledge에서 온 인용마다:
1. 원문(PDF/Web)을 확보할 수 있는가?
   Yes → 원문에서 해당 주장을 직접 확인 후 원저자 인용
   No  → 둘 중 하나를 택한다:
         (a) 간접 인용으로 명시: "as reported in [Knowledge source]"
         (b) [unverified secondary citation] 표기 후 사용자에게 보고
2. 어떤 경우에도 미확인 2차 인용을 원문 확인한 것처럼 제시하지 않는다
```

### V4: 파생 수치 검증 (내부 모순 차단)

```
1. 본문의 모든 파생 수치(비, 백분율 변화, fold-change, 예측값, 감쇠 상수)를 목록화
2. 데이터 파일이 있으면 scripts/derive.py 또는 Bash로 재계산해 대조
   - 불일치 → 본문 수정. 이미지 판독 기반이면 ~ 표기와 저자 확인 표시 유지
3. 요약 문장 대조: "감소의 대부분이 X–Y 구간", "[지점] 이후 안정" 같은 문장을 단계별
   변화(derive.py change)와 비교. 맞지 않으면 문장을 고친다
4. 입력에 없는 값으로 만든 파생량(요약 통계만 있는 변수의 지점별 값, 결측 구간 보간)이
   있으면 삭제
5. 통계량(r, R², 기울기, p값)이 본문에 있으면 출처(사용자 데이터 또는 명시한 계산)를 확인.
   없으면 삭제
```

파생 수치는 계산과 가정을 함께 저자에게 알린다.

### V5: 소스별 검증

```
Knowledge 기반: 원본 마크다운 파일과 대조 + 2차 인용 여부 판정 (V3 참조)
PDF 기반: 논문 메타데이터 재확인
Web 검색: URL 접근 가능 여부 확인 (접근일은 수시 변경 페이지에만 표기)
My Data:
  - 그림/표 번호와 본문 참조가 일치하는지 확인
  - 이 섹션이나 단락의 자료로 받은 그림·표가 본문에 모두 언급되었는지 역방향 확인
  - 이미지 판독 수치가 근사(~) 표기되었는지 확인
```

### 보고

평소에는 저자가 확인하거나 정해야 할 것만 한 번 알린다(SKILL.md §Output Format). 아래 표는 저자가
요청하거나 섹션 전체를 마쳤을 때 쓰고, 해당하는 표만 채운다.

```markdown
## Reference Verification Report

### Summary
- **총 본문 인용 수**: N개
- **총 참고문헌 수**: N개
- **내 데이터 참조 수**: Figure N개, Table N개
- **매칭 성공**: N개 중 N개
- **검증 상태**: ✅ PASS / ⚠️ ISSUES FOUND

### Citation-Reference Matching

| 상태 | 인용 | 참고문헌 |
|------|------|----------|
| ✅ | (Chen et al., 2024) | Chen, A., et al. (2024). Title... |
| ❌ Missing | (Park et al., 2022) | [NOT FOUND IN REFERENCES] |
| ⚠️ Orphan | - | Lee, C., et al. (2021). [NOT CITED] |

### Claim-Source Fidelity

| 상태 | 본문 주장 | 인용 | 대조 결과 |
|------|----------|------|----------|
| ✅ | [주장 요약] | (Chen et al., 2024) | 원본 p.5에서 확인 |
| ⚠️ Overstated | [주장 요약] | (Kim et al., 2023) | 원본은 "suggests" — 문장 약화함 |
| ⚠️ Unverified | [주장 요약] | (Park et al., 2022) | 원문 미확보 — [unverified claim] 표기 |
| ⚠️ Secondary | [주장 요약] | (Lee, 2021) | Knowledge 경유, 원문 미확인 |
| ❌ Contradicted | [주장 요약] | (Cho et al., 2020) | 원본은 반대 결론 — 삭제함 |

### My Data Reference Check

| 상태 | 본문 참조 | 파일 | 수치 등급 |
|------|----------|------|----------|
| ✅ | Figure 1 | fig1_isotope_scatter.png | 원자료 기반 (정확) |
| ⚠️ | Figure 2 | fig2_timeseries.png | 이미지 판독 (~근사, 저자 확인 필요) |
| ❌ | Figure 3 | [FILE NOT FOUND] | - |
| ⚠️ Unreferenced | - | table2_summary.csv | 제공되었으나 본문에서 미언급 |

### Derived-Number Check

| 상태 | 본문 수치 | 재계산 값 | 계산 (명령) | 가정 |
|------|----------|----------|------------|------|
| ✅ | [본문의 파생 수치] | [재계산 값] | derive.py data.csv ratio [X] [Y] | [Y] 보존성 |
| ❌ → 수정 | "most of the decrease occurred between [A] and [B]" | [가장 크게 줄어든 구간과 비율] | derive.py data.csv change [X] | — |

### Format Validation

| 참고문헌 | APA 7 | 누락 필드 |
|----------|-------|-----------|
| Chen et al. (2024) | ✅ | - |
| Kim et al. (2023) | ⚠️ | [missing: DOI] |

### Source Verification

| 소스 유형 | 항목 수 | 검증됨 | 미검증 |
|-----------|---------|--------|--------|
| Knowledge | 5 | 5 | 0 |
| PDF | 2 | 2 | 0 |
| Web | 1 | 1 | 0 |

### Issues to Fix
1. ❌ (Park et al., 2022) - References에 추가 필요
2. ⚠️ Kim et al. (2023) - DOI 추가 필요

### Verification Status
**⚠️ ISSUES FOUND** — 2 items to fix (see "Issues to Fix" above)
모든 항목 통과 시: **✅ PASS** — no issues

> PASS는 **이번 실행의 검사에서 문제를 찾지 못했다**는 뜻이지, 원고가 옳다는 보증이
> 아니다. 자기 보고이므로 저자 검토가 필요하다.
```

---

## 4. 검증 후 수정 규칙

아래 표의 "저자에게 알림"은 저자에게 전할 말에 적는다는 뜻이다. 답을 기다리며 멈추지 않는다.
지도가 단락에 준 주장이 틀렸을 때는 SKILL.md §Write one paragraph at a time을 따른다.

고치거나 지운 문장은 그 단락 안에서 다시 읽는다. 주장이 달라졌으면 V3 또는 V4를 다시 한다.
한국어 번역은 이 확인이 끝난 뒤에 한다.

**대원칙:** 직접 연 원본(Knowledge, PDF, 웹에서 찾은 논문)에 보이는 정보만 더한다. DOI·URL·연도·저자·
페이지를 추론하거나 지어내지 않는다. 참고문헌 목록은 본문에 맞춰 스스로 정리하고 한 줄로 알린다.
저자가 준 목록의 항목과 주장이 달라지는 일만 저자에게 묻는다.

| 문제 | 처리 | 저자에게 알림 |
|------|------|------------|
| APA 7 형식 오류 (기존 정보 재배열) | 자동 재포맷 (새 사실 추가 없음) | - |
| 누락 필드 | 연 원본에 있으면 보완, 없으면 `[missing: field]` 유지 (추측 금지) | ✅ |
| 누락된 참고문헌 | 연 원본에 서지가 있으면 추가, 없으면 보이는 필드만 적고 나머지는 `[missing: field]` | ✅ |
| 고아 참고문헌 | 이번 실행에서 만든 항목이면 삭제. 저자가 준 항목이면 남겨 두고 지울지 묻는다 | ✅ |
| Figure/Table 번호 불일치 | 번호를 바꾸지 않고 알린다 | ✅ |
| 주장이 인용 원본보다 강함 (과장) | 원본이 지지하는 수준으로 문장 약화 | ✅ |
| 주장을 원본에서 확인 불가 | 문장 삭제 금지 — `[unverified claim]` 표기 후 보고 | ✅ |
| 원본이 주장과 반대로 말함 | 문장을 지우고, 지운 내용과 까닭을 알린다 | ✅ |
| Knowledge 경유 인용의 원문 미확보 | `[unverified secondary citation]` 또는 간접 인용으로 전환 | ✅ |
| 이미지 판독 수치 | `~` 근사 표기 유지 — 정확값으로 바꾸지 않는다 | ✅ |
| 이 연구의 분석, 읽은 문헌, 명시한 가정 가운데 어느 것도 받치지 않는 인과·기전 진술 | 가설로 표시하고 까닭을 적거나, 까닭도 없으면 `[interpretation needed — no supporting source]` 표기 | ✅ |

> 원본 소스가 없는 정보는 **절대 자동으로 추가하지 않는다.** 검증되지 않은
> 항목은 `[missing]`으로 남기고 사용자에게 보고한다.
> 마찬가지로 **확인되지 않은 주장을 조용히 삭제하지도 않는다** — 표기하고 보고해
> 저자가 판단하게 한다.

---

**Version**: 1.4.0
