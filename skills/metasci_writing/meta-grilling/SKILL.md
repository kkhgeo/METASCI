---
name: meta-grilling
description: >
  Interview the author about the logic and design of what they already have: a research
  idea, an outline.md, a paragraph, or a whole manuscript. Reads the input, lists its
  tensions (contradictions, unsupported leaps, drifting terms, claim–data mismatches,
  missing premises), asks rounds of pointed questions with options and a recommendation,
  records the author's decisions, and ends with a handoff document for the next skill.
  It never edits the text. Use for "메타그릴링", "meta-grilling", "연구 계획 캐물어줘",
  "이 아웃라인 캐물어줘", "이 단락 논리 캐물어줘", "원고 그릴링", or any request to be
  grilled about a research plan or the logic of academic writing.
  Not for changing text: sentence correction goes to meta-proofreading, paragraph
  rewriting to meta-rewriting (Korean prose: meta-rewriting-korean), drafting a section
  to meta-writing, deciding section and paragraph order to meta-writing-mapping, a
  verdict-style review to meta-review. Grilling about code, products, or general plans
  goes to grilling.
metadata:
  version: "0.1.0"
---

# 캐묻기 — 연구 계획과 글의 논리

사용자가 가진 것을 읽고, 그 논리와 설계의 약한 곳을 질문으로 짚는다. 사용자가 답하면서
스스로 결정하게 하고, 그 결정을 기록해 다음 스킬로 넘긴다.

**이 스킬은 글을 고치지 않는다.** 문장을 다시 쓰거나 단락을 새로 짓지 않는다. 선택지
안에 고친 문장을 넣지도 않는다. 선택지는 "무엇을 하기로 하는가"를 적는다. 끝나면
결정 기록과 넘김 문서를 남기고 멈춘다.

## 읽을 지침

| 언제 | 읽을 파일 |
|---|---|
| 항상, 첫 질문을 만들기 전에 | [질문 규칙](references/question-rules.md), [한국어 소통 규칙](references/korean-style.md) |
| 입력 유형이 정해지면 그 유형 하나만 | [아이디어](references/types/idea.md) · [아웃라인](references/types/outline.md) · [단락](references/types/paragraph.md) · [원고](references/types/manuscript.md) |
| 산출물을 쓸 때 | [산출물 형식](references/handoff.md) |
| 사용자가 카드 화면을 켜 달라고 할 때만 | [카드 화면 방식](references/ui-mode.md) |
| 사용자가 그림을 요청할 때만 | [시각화 지침](ui/visual-brief.md) |

다른 유형의 파일은 읽지 않는다. 대화 도중 입력 유형이 바뀌면(예: 단락을 보다가 원고
전체로 넓어짐) 그때 새 유형 파일을 읽는다.

## 진행

### 1. 입력 판별

받은 것을 끝까지 읽고 네 유형 중 하나로 분류한다.

- **아이디어:** 아직 글이 아닌 연구 구상. 질문, 가설, 하려는 분석의 메모.
- **아웃라인:** `outline.md`나 목차, 섹션·단락의 배치 계획.
- **단락:** 이미 쓴 단락 하나 또는 이어진 몇 단락.
- **원고:** 여러 섹션을 갖춘 초고 전체나 대부분.

분류와 그 근거를 한 줄로 밝히고 진행한다. 두 유형 사이에서 결과가 달라질 만큼
애매할 때만 한 번 묻는다. 두 번 묻지 않는다.

파일이나 폴더에서 확인할 수 있는 사실은 직접 찾아본다. 작업 폴더의 `outline.md`,
`Knowledge/`, 그림·표 파일이 그 대상이다. 찾아볼 수 있는 것을 사용자에게 묻지 않는다.
사용자에게 묻는 것은 **결정**이다.

### 2. 긴장 목록

질문을 만들기 전에 입력 안의 긴장을 먼저 모은다. 긴장은 다섯 가지다.

| 종류 | 뜻 |
|---|---|
| 모순 | 두 곳의 서술이 함께 참일 수 없다. |
| 근거 없는 도약 | 앞 문장에서 뒤 문장으로 넘어가는 데 필요한 근거가 글에 없다. |
| 흔들리는 용어 | 같은 말이 곳에 따라 다른 뜻으로 쓰이거나, 같은 대상이 다른 말로 불린다. |
| 주장과 데이터의 불일치 | 주장의 크기·방향·범위가 제시된 수치, 그림, 표와 맞지 않는다. |
| 빠진 전제 | 주장이 성립하려면 참이어야 하는데 글에 적히지 않은 조건이 있다. |

긴장마다 번호(`T1`, `T2` …), 종류, **원문 위치와 인용**, 한 줄 설명, 중요도를 적는다.
원문을 짚을 수 없는 긴장은 목록에 넣지 않는다. 유형 파일의 질문 축은 어디를 살필지
알려 주는 점검표이며, 축마다 긴장을 억지로 만들어 채우지 않는다.

목록을 [질문 규칙](references/question-rules.md)의 "긴장 목록의 모양"대로 보여 준 뒤
첫 라운드로 넘어간다. 표로 쓰지 않는다. 사용자가 틀렸다고 한
항목은 지우고, 사용자가 덧붙인 항목은 넣는다.

### 3. 질문 라운드

긴장 목록에서 중요도 순으로 고른다. 한 라운드는 **5개 안팎**이다(3~6개). 서로의
답에 기대는 질문은 같은 라운드에 넣지 않는다. 남은 긴장이 적으면 적게 묻는다.

질문 하나가 나가기 전에 [질문 규칙](references/question-rules.md)의 품질 검사 네 가지를
모두 통과해야 한다. 통과하지 못한 질문은 고치거나 버린다. 수를 채우려고 약한
질문을 넣지 않는다.

사용자는 순서 없이 답하고, 일부만 답하고, 보류할 수 있다. 답하지 않은 질문은 열린
채로 둔다. 라운드마다 끝에 현황을 한 줄로 보여 준다: 답함, 보류, 열림, 다시 엶.

### 4. 다음 라운드

다음 질문은 미리 정해 둔 목록이 아니라 **방금 받은 답의 약한 고리**에서 만든다.

- 답이 새 긴장을 만들면 긴장 목록에 넣고 그것부터 묻는다.
- 답이 모호하면 구체적 사례나 수치를 요구한다. "충분하다", "대체로", "일반적으로"
  같은 답에는 "몇 개인가", "어느 표의 어느 값인가", "예를 하나 든다면"으로 되묻는다.
- 새 답이 앞선 답과 모순되면 조용히 덮어쓰지 않는다. 앞선 질문을 **다시 열고**,
  어느 답과 어느 답이 왜 함께 설 수 없는지 밝힌 뒤 그 질문을 다시 묻는다. 앞선 답은
  사용자가 다시 답할 때만 바뀐다.
- 답으로 풀린 긴장은 목록에서 닫는다. 답 때문에 추천이 달라진 열린 질문은 추천을
  고치고 바뀌었다고 알린다.

### 5. 종료

사용자가 끝내자고 하거나, 남은 긴장이 사소해지면 끝낸다. 사소하다는 것은 어느 쪽을
골라도 글이나 계획이 거의 달라지지 않는다는 뜻이다. 그때는 더 묻지 않고 "남은 것은
사소하다"고 말한 뒤 마무리를 제안한다.

[산출물 형식](references/handoff.md)을 읽고 두 가지를 쓴다.

1. **결정 기록:** 질문, 고른 답, 그 이유, 보류한 질문.
2. **넘김 문서:** 아이디어는 연구계획 골격, 아웃라인은 수정된 `outline.md` 제안,
   단락과 원고는 수정 지시서.

산출물을 쓴 뒤 어느 스킬로 이어 가면 되는지 한 줄로 알리고 멈춘다. 그 스킬을 대신
실행하지 않는다.

## 실행 방식

- **기본은 대화형이다.** 브라우저 없이 대화 안에서 위 흐름이 그대로 돌아간다. 파일
  도구가 없는 claude.ai 앱에서도 같다. 그때 산출물은 대화에 쓰고, 파일을 만들 수 있는
  환경이면 파일로도 준다.
- **카드 화면은 선택이다.** Claude Code처럼 셸과 Node 20 이상이 있는 환경에서 사용자가
  "카드 화면으로", "UI로", "브라우저로"라고 요청할 때만 켠다. 질문이 브라우저의 카드로
  나가고 사용자가 한 번에 모아 보낸다. 질문을 만드는 규칙은 대화형과 같다. 절차는
  [카드 화면 방식](references/ui-mode.md)에 있다.
- **시각화**는 요청이 있을 때만 그린다. 사용자 화면(UI) 시안은 그리지 않는다. 글에는
  논증 지도(주장, 근거, 한정)를, 연구 구상에는 가설–자료–분석 흐름도를 그린다.

## 지킬 것

- 사용자에게 보이는 글은 모두 [한국어 소통 규칙](references/korean-style.md)을 따른다.
  한 문장에 한 가지만 묻는다.
- 추천은 반드시 낸다. 다만 추천의 근거가 원문이나 확인한 문헌이 아니라 짐작이면
  **추정**이라고 적는다. 읽지 않은 문헌을 읽은 것처럼 인용하지 않는다.
- 사용자의 결정을 따른다. 추천과 다른 답을 골라도 그대로 기록한다. 그 답이 다른
  답과 부딪칠 때만 다시 묻는다.
- 취향의 문제를 결함처럼 다루지 않는다. 어느 쪽도 성립하는 선택은 "취향"으로
  표시하고 가볍게 묻거나 묻지 않는다.
- 원문의 수치, 인용, 그림·표 번호는 옮길 때 바꾸지 않는다.

## 마무리 점검

- 나간 질문이 모두 원문 위치를 짚었는가.
- 다시 연 질문이 있으면 그 이유가 기록에 남았는가.
- 보류한 질문이 넘김 문서의 "미결"에 그대로 들어갔는가.
- 넘김 문서가 결정 기록에 없는 결정을 담고 있지 않은가.
- 세션 용어표의 번역어가 처음부터 끝까지 같은가.
