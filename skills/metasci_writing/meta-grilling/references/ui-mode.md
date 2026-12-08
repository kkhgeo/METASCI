# 카드 화면 방식

사용자가 "카드 화면으로", "UI로", "브라우저로"라고 요청할 때만 쓴다. 질문이 로컬
브라우저 페이지의 카드로 나가고, 사용자는 순서 없이 답을 모아 한 번에 보낸다.

화면과 서버는 [grill-with-ui](https://github.com/jasonku09/grill-with-ui)(MIT, Jason Ku)를
그대로 가져온 것이다. `../ui/` 폴더에 있다. 출처와 바꾼 것은 `../ui/_SOURCE.md`에 있다.

## 쓸 수 있는 조건

- 셸 도구와 Node 20 이상이 있어야 한다. `node --version`으로 확인한다.
- 사용자가 이 컴퓨터의 브라우저를 볼 수 있어야 한다.
- 둘 중 하나라도 안 되면(claude.ai 앱, 원격 환경) 그 사실을 한 줄로 알리고 대화형으로
  진행한다. 카드 화면이 없어도 인터뷰의 내용은 같다.

## 두 파일의 역할

- **기계적인 절차**는 `../ui/PROTOCOL.md`(원본 SKILL.md)를 따른다. 세션 만들기, `patch`로
  상태 고치기, 서버 띄우기, 전송(send) 받기, 대기 방식, `state.json`의 구조가 거기에 있다.
  그 파일의 `$SKILL`은 `ui/` 폴더의 절대 경로다.
- **무엇을 묻고 무엇을 남기는가**는 이 스킬의 규칙을 따른다. 아래 "바꿔 읽을 것"이
  원본과 다르면 아래가 이긴다.

카드 화면을 켜기 전에 SKILL.md의 1단계(입력 판별)와 2단계(긴장 목록)를 대화에서 먼저
끝낸다. 긴장 목록을 터미널에 보여 준 뒤 화면을 연다.

## 바꿔 읽을 것

| 원본(PROTOCOL.md) | 이 스킬에서 |
|---|---|
| 한 라운드에 독립 질문 최대 3개 | 5개 안팎(3~6개). SKILL.md 3단계를 따른다. |
| 질문은 설계 나무의 다음 가지 | 질문은 긴장 목록과 방금 받은 답의 약한 고리에서 나온다. |
| 기본 축 `ux / correct / risk / cost` | 아래의 네 축으로 첫 patch에서 바꾼다. |
| `rec.why`는 가장 약한 축을 밝힌다 | `rec.why`는 근거, 추정 여부, 틀리는 경우를 적는다. |
| Visualize는 prototype 또는 diagram | 언제나 `"kind": "diagram"`. 논증 지도나 가설–자료–분석 흐름도만 그린다. |
| 그림 규칙은 `$SKILL/visual-brief.md` | 같은 경로지만 내용은 이 스킬의 시각화 지침이다. |
| Finish는 설계 문서를 쓴다 | [산출물 형식](handoff.md)의 결정 기록과 넘김 문서를 쓴다. |
| `durable` 표시 | 쓰지 않는다. 기본값 `false`로 둔다. |
| 터미널에 찍는 한 줄은 영어 예시 | 한국어로 쓴다. |

질문 품질 검사와 한국어 소통 규칙은 카드에도 똑같이 적용한다.

## 세션 만들기

작업 폴더에서 실행한다.

```sh
node $SKILL/server.mjs new --topic "<주제>" --intent "<사용자가 말한 목적, 한두 문장>" --doc "Grilling_<주제>/decisions.md"
```

이후의 시작 절차(서버 띄우기, URL 알리기, 듣기)는 PROTOCOL.md의 Start를 따른다.
세션 파일은 원본과 같은 곳(`~/.grill-with-ui/`)에 쌓인다.

Windows에서 셸이 PowerShell이면 heredoc을 쓸 수 없다. patch 내용을 파일에 쓰고
`patch --session <세션> --file <경로>`로 넘긴다.

## 첫 patch

축, 용어표, 첫 라운드를 한 번에 넣는다.

```json
{
  "agent": { "status": "waiting" },
  "note": "긴장 7개를 찾았습니다. 먼저 5개를 묻습니다.",
  "axes": [
    { "key": "logic", "name": "논리" },
    { "key": "evidence", "name": "근거" },
    { "key": "reviewer", "name": "심사 방어" },
    { "key": "effort", "name": "추가 작업" }
  ],
  "terms": [
    { "term": "교란 요인(confounder)", "def": "원인과 결과 양쪽에 영향을 주어 둘의 관계를 흐리는 요인", "avoid": ["혼란 변수"] }
  ],
  "questions": [ … ]
}
```

축은 세션 도중에 바꾸지 않는다. 각 선택지를 네 축으로 평가한다.

| 축 | `good` | `poor` |
|---|---|---|
| `logic` 논리 | 다른 부분과 어긋나지 않고 도약이 없다 | 모순이나 도약이 남는다 |
| `evidence` 근거 | 지금 있는 자료가 주장을 받친다 | 받칠 자료가 없다 |
| `reviewer` 심사 방어 | 심사자의 예상 질문에 답이 준비된다 | 공격받을 자리가 남는다 |
| `effort` 추가 작업 | 고칠 것이 적다 | 새 분석이나 큰 재작성이 든다 |

해당하지 않는 축은 `na`로 둔다. 평가가 추정이면 `rec.why`에 추정이라고 적는다.

## 질문 하나를 카드에 옮기는 법

페이지는 굵게, 기울임, `코드`, 링크만 그린다. 목록과 표는 글자 그대로 나오므로 문장으로 쓴다.

| 카드 필드 | 넣는 것 |
|---|---|
| `title` | 질문 제목. 한 문장, 한 가지. |
| `body` | `**짚는 곳:** 위치와 인용.` 다음에 `**왜 묻는가:** 한두 문장.` |
| `options[].text` | 선택지의 결정 내용, 그 뒤에 ` → 고르면: 달라지는 것 한 줄`. 카드에서는 한 칸에 둘을 함께 넣는다. |
| `options[].ratings` | 네 축의 평가. `취향` 질문에는 넣지 않는다. |
| `rec.option` / `rec.options` | 추천하는 선택지. 여러 개 선택 가능한 질문은 `multi: true`와 `rec.options`. |
| `rec.why` | `근거: …` (추정이면 `추정: …`), 이어서 `이 추천이 틀리는 경우: …`. |
| `level` / `levelReason` | `skim`=가볍게, `check`=확인, `careful`=신중히, `yours`=취향. `levelReason`은 한국어 한 구절: "중요하고 답이 팽팽함". |
| `deps` | 이 질문이 기대는 앞선 질문의 번호. |

긴장 번호는 `body`의 첫머리에 적어 둔다: `(T3)`.

## 전송을 받았을 때

절차는 PROTOCOL.md의 "Handling a send"다. 그 위에 이 스킬의 규칙을 얹는다.

- `answer`: 기록한다. 답이 자유 서술이고 모호하면 그 질문의 `thread`에 사례나 수치를
  요구하는 되물음을 적고, 질문은 `status: "reopened"`, `answer: null`로 다시 연다.
- **앞선 답과 부딪치는 답**이 오면 덮어쓰지 않는다. 앞선 질문을 `status: "reopened"`,
  `answer: null`, `updated: true`로 다시 열고, 그 `thread`에 어느 답과 어느 답이 왜
  함께 설 수 없는지 적는다. `rec`은 새 사정에 맞게 고친다. 방금 온 답은 그대로 기록한다.
- `thread`: 그 질문만 토론한다. 토론은 답이 아니다.
- `explore`: 선택지마다 장점과 단점을 둘에서 넷씩 적는다. 추천한 선택지의 단점도
  솔직하게 적는다.
- `defer`: 보류로 기록한다. 결정 기록의 "보류한 질문"에 들어간다.
- 다음 라운드는 SKILL.md 4단계대로 만든다. 남은 긴장이 사소해지면 질문을 더하지 않고
  `note`에 "남은 것은 사소합니다. Finish grill을 누르면 결정 기록을 씁니다."라고 적는다.

터미널에는 한 줄만 찍는다: `캐묻기: 전송 3 처리 (Q2 → B, Q4 토론). 4라운드 질문 2개.`

## 화면의 영어 버튼

페이지의 버튼은 영어다. 화면을 처음 열 때 터미널에서 한 번 알려 준다.

- **Send to Agent**: 모아 둔 답과 메모를 한 번에 보냄
- **Defer / Reopen**: 보류 / 다시 열기
- **Explore deeper**: 선택지별 장단점 표 요청
- **Visualize**: 논증 지도나 흐름도 요청
- **Finish grill**: 끝내고 결정 기록과 넘김 문서 쓰기

## 시각화

절차는 PROTOCOL.md의 Visualize다. 하위 에이전트에게 주는 지시문에서 `Kind`와
`Context` 줄을 아래로 바꾼다.

> Kind: **diagram**. 종류: **논증 지도** | **가설–자료–분석 흐름도**.
> 원문: `<원고나 단락, outline.md의 경로>` (있으면).

아이디어 유형은 흐름도, 나머지 유형은 논증 지도가 기본이다. 사용자가 다른 쪽을
요청하면 그쪽을 그린다. 사용자 화면(UI) 시안은 요청이 와도 그리지 않고, 그 이유를
시각화의 `thread`에 한 줄로 답한다.

## 끝내기

`finish`가 오면 PROTOCOL.md의 Finish 대신 아래를 한다.

1. [산출물 형식](handoff.md)을 읽고 `Grilling_<주제>/decisions.md`와 넘김 문서를 쓴다.
2. `"finished": { "doc": "Grilling_<주제>/decisions.md" }`와
   `"agent": { "status": "waiting", "handled": <seq> }`를 한 patch로 보낸다.
3. 시각화가 있으면 PROTOCOL.md의 Finish 3단계대로 결정과 맞춘 뒤
   `Grilling_<주제>/argument-map.html`(또는 `study-flow.html`)로 복사하고
   `finished`에 `visual` 경로를 더한다.
4. 서버를 멈춘다(PROTOCOL.md의 Finish 4단계).
5. 터미널에 두 문서의 경로와, 이어서 쓸 스킬을 한 줄로 알린다.
