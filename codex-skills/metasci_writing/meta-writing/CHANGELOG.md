# CHANGELOG — meta-writing (metasci_writing / finalized)

## 1.10.0 (2026-12-22)

모델의 판단을 막거나 사실과 다른 기록을 만들던 규칙을 고쳤다 (사용자 결정). 사실 확인 규칙은 그대로다.

- **AI Assistance Log:** "통계 재계산 없음", "모든 인용 확인"처럼 미리 채워 둔 문장을 없앴다. 이번
  실행에서 한 일과 하지 않은 일만 적는다.
- **인과·기전 진술:** 인용 문헌만 근거로 인정하던 점검 항목을 고쳤다. 이 연구의 분석, 읽은 문헌,
  명시한 가정이 모두 근거가 되고, 가설은 가설로 표시한다. SKILL.md의 해석 경계와 같아졌다.
- **핵심 메시지:** 메시지와 맞지 않는 단락을 지우라는 규칙을 없앴다. 차이가 없거나 예상 밖인 결과는
  남기고, 어긋나면 메시지를 고친다.
- **인용 개수:** `min_citations`와 섹션별 단락당 개수를 없앴다. 뒷받침이 필요한 주장에 인용을 단다.
- **문장 틀:** 출력 양식의 단락 틀, 그림 유형별 문장 틀 네 개, 표 비교 문장 틀을 뺐다.
- **파생 분석:** 패턴을 설명하는 단락에서만 한다. 설명 2-4개, 단락당 파생 결과 1-2개라는 개수를
  없앴다.
- **분량:** 단락 수 1-3과 단락당 150-250단어 기본값을 없앴다. 지도, 학술지, 저자가 정한 분량을 따르고
  없으면 주장에 맞춘다. 설정 양식에는 `length` 한 줄만 둔다.
- **예시:** 평가용 자료의 정답이던 숫자(As/SO4, 69%)를 자리 표시로 바꿨다.

## 1.9.0 (2026-12-22)

구조 지도가 있으면 지도의 구조와 주장을 가져와, 저자에게 묻고, 한 단락씩 쓴다 (사용자 결정).
실제 원고의 `outline.md`와 대조해 고쳤다.

- **한 단락씩:** 저자만 답할 수 있는 것을 묻고, 쓰고, 넘긴 뒤 의견을 기다린다. 지도에 이미 있는
  계획을 다시 승인받지는 않는다. 지도 없이 쓸 때는 전과 같이 섹션을 한 번에 쓴다.
- **필요한 부분만 읽는다.** 제목 목록에서 핵심 메시지, 전체 구성, 해당 섹션, 결정 기록을 고른다.
- **가장 나중의 결정을 따르고,** 이미 쓴 단락은 다시 쓰지 않는다.
- **지도의 집필 규칙(시제, 금지한 말, 쓸 수 있는 숫자, 빈 사실의 표시)이 스킬의 기본값보다 앞선다.**
- **오류 수정:** 지도에 핵심 메시지가 없다고 적은 것, 메모를 말끝(-다/-습니다)으로 가르던 것.

## 1.8.0 (2026-12-22)

맵핑 결과에서 바로 집필을 시작하게 했다. 사용자가 실제로 쓰는 방식이 `writing.local.md` 없이
`meta-writing-mapping`의 결과를 넘기는 것이기 때문이다.

- **시작 자료:** 구조 지도, `writing.local.md`, 작업 폴더 순으로 찾는다. `writing.local.md`는 선택
  사항이며, 없다고 묻거나 만들라고 권하지 않는다. 설정이 없으면 작업 명세의 기본값을 쓴다.
- **구조 지도 읽는 법을 추가했다.** 단락 수와 순서와 주장은 지도를 따르고, 자료 파일은 지도에 적힌
  이름으로 직접 찾는다. 지도는 계획이지 근거가 아니므로 수치와 주장을 원자료와 대조한다.
- **단락 수 1-3 제한과 단락 삭제 규칙**은 지도에서 온 단락에 적용하지 않는다.

## 1.7.0 (2026-12-22)

글을 쓰는 순서를 바꾸고 SKILL.md에 남아 있던 매뉴얼 내용을 정리했다 (사용자 결정).

- **순서:** 섹션 매뉴얼과 `common.md`를 자료보다 먼저 읽는다. Results·통합형·Discussion은 내
  데이터를 문헌보다 먼저 읽는다. 시작할 때는 빠진 정보만 묻고, 골격에서도 저자
  확인을 기다리지 않는다(사용자 결정). 골격 표는 출력 A)에 싣는다. 핵심
  인용은 골격 단계에서 원문과 대조하고, 검증에서 고친 문장은 다시 확인한다. 한국어 번역은 검증
  뒤에 한다.
- **Loop 번호:** 2 내 데이터 기술, 3 문헌, 4 파생 분석과 비교, 5 공백 확인. 옛 Loop 5(집필)는
  Phase 3이다.
- **SKILL.md에서 제거:** 섹션별 내용 표, 해석 배치의 중복 설명, 초록 분량 안내, 인용 선택 기준
  (universal 10번으로 옮김). 해석을 놓는 기준은 `04_results.md` 3번에만 둔다.
- **`writing_template.md`:** 새 매뉴얼과 어긋나던 정렬 원칙과 섹션별 문장 틀을 뺐다.
- **오류 수정:** `min_citations`의 뜻과 단락 수 기본값을 설정 양식과 맞춤, 작업 명세에
  Conclusion·Abstract·투고 저널 추가, 최신 연구 기준을 최근 3년으로, 검증 단계 수 표기.

## 1.6.1 (2026-12-22)

- **`claude_writing_manual/00`–`06` 축약** (사용자 결정). 32,033자에서 22,992자로 줄였다.
  표현 표, SKILL.md·universal과 겹치는 지침, 섹션 초안과 무관한 지침을 뺐다.
- **초록을 쓸 때 `DECISIONS.md`를 읽지 않는다.** 저널에 물을 내용을 `01_title_abstract.md`에
  넣었고, `DECISIONS.md`는 사용자가 출처를 물을 때만 연다.
- Results의 해석 배치는 `04_results.md` 3번, 통합형은 `05_discussion.md` 7번이다.

## 1.6.0 (2026-12-22)

섹션별 매뉴얼과 섹션 가이드를 섹션마다 영어 파일 하나로 통합했다 (사용자 결정).

- **`claude_writing_manual/01`–`06` 재작성.** 각 파일이 섹션에 들어갈 내용과 쓰는 방법을 함께
  담는다. 인용문과 출처 기록은 뺐고, 원본은 `meta-rewriting/references/source-records/`에 있다.
- **`section_guides/`에서 섹션 파일 6개 삭제.** `common`, `figures_tables`, `web_search`만 남겼다.
- **어긋나던 지시를 하나로 정했다.** Results의 해석 허용, 논문 구성 안내 단락 제외, 목적은
  문장으로 서술, 초록 분량은 저널 기준, 초록 배경은 공백에 필요한 만큼, 결론의 강도는 근거에 맞춤.
- **두 원본에 없던 기준을 보탰다.** Methods의 바탕시료·검출한계·결측 처리, 탐색 연구에 가설을
  사후에 만들지 않기, 새로움의 주장은 문헌 검색이 뒷받침할 때만 쓰기 등.
- SKILL.md의 읽기 목록을 다섯에서 넷으로 줄이고, 참조 경로와 meta-writing-insight를 맞췄다.

## 1.5.0 (2026-12-22)

공통 매뉴얼을 집필 전에 반드시 읽을 원칙으로 다시 썼다 (사용자 결정: 매뉴얼 구조는 유지하고,
출처 기록은 빼고, SKILL.md와 겹치면 SKILL.md를 정리한다).

- **`claude_writing_manual/00_universal.md` 재작성.** 54개 항목을 영어 원칙 16개로 줄였다.
  영역은 단락과 흐름, 문장, 단어, 학술적 논증이며, 원칙이 부딪칠 때 명료성을 우선한다는
  기준을 맨 앞에 두었다. 인용문과 출처 기록은 뺐다. 원본은
  `meta-rewriting/references/source-records/00_universal.md`에 있다.
- **현행 규칙과 어긋나던 6개를 고쳤다** (9 닫는 문장, 10 용어 바꿔 쓰기, 17 인칭, 36 비유,
  44 글머리표, 48 Results의 해석).
- **SKILL.md에서 제거:** Paragraph Writing Rules, 1인칭·주장 강도 문단, 인용 동사 항목,
  Phase 3.5 언어 점검의 중복 항목. 인용·결측·근사값·해석 경계 규칙은 그대로 둔다.
- **`section_guides/common.md`:** universal과 겹치는 항목을 빼고, 섹션마다 달라지는 설정과
  바꿔 쓸 표현만 남겼다.
- `introduction.md`에 가설을 영가설 형태로 쓰지 않는다는 구절을 추가했다.
- `INDEX.md`, `_SOURCE.md`, 옛 원칙 번호를 가리키던 곳, meta-writing-insight를 맞췄다.

## 1.4.1 (2026-12-22)

- **`section_guides.md`를 섹션별 파일로 분리** (사용자 결정). 한 섹션을 쓸 때 다른 섹션의
  지침까지 읽지 않게 하려는 것이며, 지침 내용은 바꾸지 않았다. `references/section_guides/`에
  `introduction` · `methods` · `results` · `discussion` · `abstract` · `conclusion`과,
  모든 섹션에서 읽는 `common`(인용 밀도·시제·태·인용 동사·약어·피할 표현), 그림·표를
  기술할 때 읽는 `figures_tables`, 웹 검색 때 읽는 `web_search`를 두었다.
- Results and Discussion 통합형 지침은 `discussion.md` 끝에 있다. 통합형은
  `results.md`와 `discussion.md`를 함께 읽는다.
- 섹션 번호는 없앴다. 5번이 두 개(그림/표 해석, Abstract)였고, 파일이 나뉘어 번호가
  필요 없다. `§3`으로 가리키던 곳은 `section_guides/results.md` §해석의 배치와 범위로 고쳤다.
- 이 파일을 참조하던 SKILL.md, 참조 파일, 매뉴얼 안내문, meta-writing-insight를 갱신했다.

## 1.4.0 (2026-12-12)

- mapping 2.8의 Results 해석 배치 기준을 반영했다. 개별 결과의 이해·평가에 필요한
  기작·문헌 비교·대안 설명·한계를 허용하며 근거와 주장 범위로 판단한다.
- `with-interpretation`을 Results 기본으로 추가하고 기존 `data-only`와
  `with-comparison`의 명시적 선택을 유지한다. 통합 Results and Discussion을
  별도 섹션 유형으로 지원한다.
- 맵핑 인계의 해석 역할·근거·범위를 입력과 개고에 반영했다. Results와 통합형의
  인용 할당량·상한, 의무적인 마무리 해석을 적용하지 않는다.
- 작성 템플릿과 파생 분석 배치를 맞췄고, 과거 매뉴얼의 분리 규칙과 고정 주장 강도보다
  현행 배치·근거 기준을 우선하도록 명시했다. 원문 출처 인용은 보존했다.

## 1.3.0 (2026-11-30)

데이터 분석 깊이 강화 (사용자 결정). 근거: `evals/meta-writing/` 1차·2차 평가에서
스킬 없는 쪽이 Results에서 앞선 이유가 파생 분석(As/SO4 비로 희석과 제거 분리)이었고,
스킬 쪽 Results는 기술 통계에 머물며 서론용 문헌(Ahn 2023)으로 분량을 채웠다.

- **파생 분석 단계 신설** — `writing_template.md` Loop 3 §3-2. 경쟁 설명을 먼저 적고
  그것을 가르는 파생량을 계산한다. 절차와 지구화학 분석 메뉴는 새 파일
  `references/data_analysis.md`. 기존 §3-2·§3-3은 §3-3·§3-4로 이동.
- **Results 규칙 완화** — `section_guides.md`. "해석·논평은 하지 않는다", "사실 대조에서
  멈춘다"를 바꿔, 내 데이터와 파생량이 직접 보여 주는 것은 Results에 쓴다. 문헌 기반
  메커니즘 논증은 여전히 Discussion. 그림 해석 가이드에 1.5단계(파생 분석) 추가.
- **Results 인용 밀도 3–4 → 0–2**, 섹션 `min_citations`는 Results에 적용하지 않음.
- **계산 수단과 검증** — `scripts/derive.py`(표준 라이브러리; 비, 희석만 가정한 예측값,
  단계·누적 변화, 1차 감쇠 상수; 결측은 보간하지 않음), allowed-tools에 Bash 추가,
  Phase 4 Step 3b(파생 수치 재계산, 요약 문장과 수치의 모순 점검).
- 유지한 설계: 초안 스킬, 본문 인라인 표시, APA 7, Results 속 짧은 토의 허용.
- 평가(`evals/meta-writing/`, 20회): 쌍대 판정(초안 기준) 20:0, 1.2.2는 14:6.
  비용은 1회 약 $0.84 (스킬 없음 $0.18).

## 1.2.2 (2026-08-19)

- description에 국문 섹션 작성 라우팅 추가 — meta-writing-korean 신설에 따름.
  본문 변경 없음. meta-writing-korean은 이 스킬의 writing_template·
  parallel-processing·citation-and-verification을 상대 경로로 읽으므로
  이 스킬과 나란히 설치되어야 한다.

## 1.2.1 (2026-08-19)

- **`language: korean` 옵션 제거** (사용자 결정). task_spec에 선언만 있고 구현
  규칙이 어디에도 없는 유령 옵션이었다 — 한국어 레지스터 기준 없이 국문 학술
  산문을 생성할 위험. 국문 단락 작업은 meta-rewriting-korean(리뷰·리라이팅),
  한국어 원고 패널 교정은 meta-proofreading-korean이 맡는다. bilingual의
  국문 번역(이해 보조용)은 그대로 유지.
- **`claude_writing_manual/_SOURCE.md` 의존 표 현행화.** meta-rewriting 행이
  낡아 있었다 — 2.3.0(2026-08-18)부터 자체 사본(`references/manual/`, 00–07 +
  DECISIONS 부분집합)을 동봉하므로 이 폴더를 더 이상 읽지 않는다.
  meta-writing-mapping과 meta-proofreading은 여전히 상대 경로로 이 폴더를
  읽으므로 **meta-writing과 나란히 설치되어야 한다**는 요구를 명시.

## 1.2.0 (2026-08 중순 — 소급 기록)

> 저장소 이력 통합(PR #14, 2026-08-18)으로 이 버전의 커밋 이력이 소실되어,
> 1.1.0 로컬 사본(codex_METASCI_repo, a61a108)과의 diff로 2026-08-19에 복원한
> 내역이다.

- **`references/claude_writing_manual/` 동봉 신설** — 327개 원리 매뉴얼 전체
  (00–12, INDEX, DECISIONS, DIAGNOSTIC-MAP, _remined). Phase 3에 "세 가지를
  이 순서로 읽는다"(template §Loop 5 → section_guides → manual) 절차와
  venue-bound 3문항(DECISIONS) · 기결정 2문항(1인칭, 중간 강도 헤징) 처리를
  추가. `_SOURCE.md`에 상류(`Z:\...\claude_writing_manual`) 및 타 스킬의
  상대 경로 접근 표를 기록.
- **description 재작성** — 트리거 중심, NOT-케이스 라우팅(교정→proofreading,
  단락→rewriting, 목차→writing-mapping, 문체→styling).
- **allowed-tools 정비** — `Task`(구명) 제거, `Grep`·`AskUserQuestion` 추가.
- **인용 밀도 단일 출처화** — `min_citations`은 섹션 전체의 서로 다른 소스
  수로 재정의하고, 단락당 밀도는 `section_guides.md` §인용 밀도 표로 일원화
  (기존 "단락당 3회 이상" 고정값 제거).
- **본문 요약을 직접 실행 가능하게** — Loop 1–4·검증 5단계 요약을 따라가면
  되고, 참조 파일은 형식·규칙 보충용으로 강등("전체를 읽어라" 지시 제거).
- **`references/parallel-processing.md` 분리 신설** — SKILL.md의 병렬 처리
  절을 이동, 디스패치 임계값(Knowledge 3+, PDF 2+, 그림+표)과 서브에이전트
  프롬프트 수록.
- Source Language Discipline 문구 정련 — Phase 4 Step 3와의 관계 명시,
  reporting verb 표를 section_guides §Reporting verb 선택으로 위임.

## 1.1.0 (2026-07-23)

`Writing_Principles_Extraction` 원리 은행(27개 소스, 대표 원리 185개) 대조 검토 결과를 반영.
은행을 통째로 이식하지 않고, 검토가 지목한 **구조적 공백 6개와 규범 충돌 4건**만 처리했다.
(검토 원본: `Z:\KKH_Research\META_SCI\Writing_Principles_Extraction\`)

**1. 인용 오귀속(misattribution) 차단 — 최대 공백이었음.**
기존 검증은 인용의 *존재*와 *형식*만 봤고, 인용된 문헌이 실제로 그 주장을 하는지는
어디서도 확인하지 않았다. Phase 4에 `Step 3: Claim-Source 내용 일치 검증`을 신설하고
검증 보고서에 `Claim-Source Fidelity` 표를 추가했다. 판정은 지지됨/과장됨/확인불가/
반대됨 4종이며, 과장은 자동 약화, 나머지는 표기 후 보고한다.

**2. 2차 인용 규율.**
Loop 2가 Knowledge 마크다운에서 뽑는 Claim-Citation 쌍은 간접 정보인데, 이를 그대로
본문에 쓰면 읽지 않은 문헌을 인용하게 된다. 스킬 아키텍처에서 직접 나오는 위험이라
`Constraints > Citation Strictness`와 검증 Step 3에 원문 추적 의무를 명시했다.
미확보 시 간접 인용 명시 또는 `[unverified secondary citation]`.

**3. 표절·패러프레이즈 규율 신설 (기존 0건).**
Knowledge·PDF 원문을 직접 읽어 문장을 만드는 스킬인데 관련 규칙이 한 줄도 없었다.
Phase 3에 `Source Language Discipline`을 추가 — 원문 문장 이식 금지, 직접인용은
따옴표+출처, 재서술 시 범위·강도·강조 이동 금지, reporting verb 다양화.

**4. Phase 3.5 개고 단계 신설.**
Phase 3(작성) 다음이 곧바로 Phase 4(인용 검증)여서 원고 자체의 논리·초점·잉여를
점검하는 슬롯이 없었다. 전역(Core message 기여 심사, 단락 삭제 테스트, 순서·커버리지)
→ 국소(문장 분할, 밀도, reporting verb, 용어 일관성) 2단 패스로 신설.
`writing_template.md`에 `Loop 5-0 골격 확정`을 넣어 산문화 전에 단락별 논지를 고정한다.

**5. 규범 충돌 4건 정합화.**
- **표·본문 중복**: `meta-rewriting/section-checklists.md`는 이미 중복을 위반으로 잡는데
  이 스킬 템플릿은 그 중복을 생성하고 있었다. Results에 명시 규칙 추가 —
  표 전체 재서술 금지, 논지에 필요한 핵심 수치 1-2개는 허용.
- **Results의 해석**: 구조 블록의 "가능한 원인 참조"를 삭제하고 원인·기전 해석을
  Discussion 소관으로 이관. `results_style: data-only | with-comparison` 분기 신설.
  평가어("Notably", "Surprisingly") 금지, 예시 문형에서도 제거.
- **`remains unclear`**: 전환어 표는 유지하되, 갭 진술을 그 표현으로 *끝내지 말고*
  결과·영향 + 인용을 덧붙이라는 단서를 Introduction 규칙에 추가.
- **능동태**: 일괄 적용 대신 섹션별 태 정책 표를 신설 (Methods·Abstract 방법 요약은
  수동 유지, Results·Discussion은 능동 권장).

**6. Figure 판독 수치의 불확실성 표기.**
Loop 3은 이미지에서 값의 범위를 뽑으라 지시하는데 검증은 그림 번호와 파일 존재만
확인해, 잘못 읽은 수치가 PASS를 통과했다. 판독 수치에 정확/근사 등급을 부여하고
근사값은 `~` 표기 + 저자 확인 대상으로 남긴다. 원자료가 있으면 그것을 우선한다.

**7. G) AI Assistance Log 출력 추가.**
저널 disclosure 요구에 대응. 개입 층위, 수행/미수행 작업, 저자 확인 필요 항목,
제출용 disclosure 초안을 출력한다. 함께 C) Main Text를 "AI 생성 초안 — 저자 검증 필요"로
프레이밍하고, E)·F)를 자기 보고로 격하해 PASS가 품질 보증이 아님을 명시했다.

**8. 기타 섹션 규칙 보강.**
Introduction(첫 문장 접근성·연구질문 명시·선행연구 개관 상한), Methods(설계 명시·비관례
방법 정당화·통계 필수 기재·윤리 정보 생성 금지), Discussion(연구질문 응답으로 시작·갭
되짚기·범위 이동 금지·외교적 비판), Abstract(독립성·조립 절차), 공통(reporting verb 표·
약어·소스 우선순위).

**채택하지 않은 것 (검토 판정에 따름):**
- 불릿·목록으로 가독성 확보 — 출처가 연구제안서 맥락이며, 저널 본문에 적용하면 산문
  출력 형식이 무너진다.
- "초기 초고와 핵심 사고는 사람이 하고 AI는 보조에 한정" — 규칙으로 넣으면 스킬이 자기
  작업을 부정하게 된다. 대신 출력 프레이밍(C 초안 명시, G 로그)으로 흡수했다.
- 은행 185개 중 적용 불가 50개(사람 습관·협업·투고 행위)와 이미 커버된 46개는 제외.

> ⚠️ 이 버전부터 GitHub `kkhgeo/METASCI` 의 `skills/metasci_writing/meta-writing`과
> 내용이 갈라진다. 1.0.1 원본은 `~/.claude/skills_backup/meta-writing_v1.0.1_pre-principles/`
> 에 보관되어 있다.

## 1.0.1
`skills/metasci_writing/`에 큐레이션된 **완성형(finalized) 본**.
`skills/writing/meta-writing` v1.0.0에서 다음 3가지를 수정했다.

1. **APA 7 인용 표기 정정.**
   본문 인용은 소스 유형과 무관하게 단일 `(Author, Year)` 형식만 사용한다.
   소스 유형 구분 기호(`*`=PDF, `†`=Web)를 본문·References에 붙이지 않는다.
   References는 저자 알파벳순 단일 목록. `Retrieved from`·접근일은 DOI 없이
   내용이 수시로 바뀌는 웹 페이지에만 쓴다. 소스 유형은 내부 추적용
   (Source Summary / 검증 보고서)으로만 기록한다.

2. **검증 후 수정의 안전장치.**
   기존 정보 재포맷은 자동, 새 사실(누락 참고문헌/필드) 추가는 검증된
   원본이 있을 때만 + 사용자 확인 후 수행한다. 없으면 `[missing]`으로
   남기며, DOI·URL·연도·저자를 추론하거나 지어내지 않는다.

3. **자가 품질점수 → 검증 상태.**
   검증 보고서 말미의 `X/10` 자가 채점을 제거하고
   `PASS / ISSUES FOUND` 상태 + 수정항목 목록으로 대체했다.

## 1.0.0
기반 버전 (`skills/writing/meta-writing` 참조): My Data vs Knowledge 분리,
writing.local.md 프로젝트 설정, 5-Loop 프로세스, 서브에이전트 병렬 처리,
progressive-disclosure 참조 파일 구조.
