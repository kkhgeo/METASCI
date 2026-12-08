# 출처와 동기화 규칙

이 폴더는 [jasonku09/grill-with-ui](https://github.com/jasonku09/grill-with-ui)에서 가져온
카드 화면과 서버다. meta-grilling의 선택 기능인 카드 화면 방식이 쓴다.

- **라이선스:** MIT, Copyright (c) 2026 Jason Ku. 전문은 이 폴더의 `LICENSE`에 있다.
  이 폴더를 복사하거나 배포할 때 `LICENSE`와 이 파일을 함께 둔다.
- **가져온 판:** commit `fc0de407ff3ca5c981304afba0ecf059ed5ce6cd` (2026-10-21).
- **가져온 날:** 2026-12-01.

## 파일별 상태

| 파일 | 상태 |
|---|---|
| `server.mjs` | 원본 그대로. 고치지 않는다. |
| `page.html` | 원본 그대로. 고치지 않는다. 버튼과 안내문은 영어다. |
| `LICENSE` | 원본 그대로. |
| `README.md` | 원본 그대로. `PROTOCOL.md`가 가리키는 설명(Use, Server commands)이 여기에 있다. |
| `PROTOCOL.md` | 원본 `SKILL.md`에서 YAML frontmatter만 떼고 첫머리에 주석을 달았다. 본문은 그대로다. frontmatter를 뗀 것은 이 파일이 별도 스킬로 잡히지 않게 하려는 것이다. |
| `visual-brief.md` | **이 스킬이 새로 쓴 것.** 원본은 UI 시안과 소프트웨어 구조도를 그리게 했고, 이 파일은 논증 지도와 가설–자료–분석 흐름도를 그리게 한다. 파일 하나로 완결, 첫머리 주석, 한 줄 답이라는 틀은 원본을 따랐다. |

가져오지 않은 것: `markdown.mjs`, `test/`, `design/`, `docs/`. 서버와 페이지는 이 파일들
없이 돌아간다. 원본의 테스트는 이 저장소에서 돌리지 않는다.

## 이 스킬이 원본과 다르게 쓰는 부분

코드는 고치지 않았다. 다른 것은 에이전트가 따르는 규칙뿐이며 모두
`../references/ui-mode.md`에 있다. 요약하면 질문을 만드는 규칙, 평가 축(논리, 근거,
심사 방어, 추가 작업), 시각화의 종류, 끝낼 때 쓰는 문서다.

## 갱신할 때

1. 원본 저장소의 새 판에서 `server.mjs`, `page.html`, `LICENSE`, `README.md`를 덮어쓴다.
2. 새 `SKILL.md`의 frontmatter를 떼고 첫머리 주석을 다시 달아 `PROTOCOL.md`로 둔다.
3. `visual-brief.md`는 덮어쓰지 않는다.
4. 원본의 `state.json` 구조나 `patch` 규칙이 바뀌었으면 `../references/ui-mode.md`의
   "바꿔 읽을 것"과 "질문 하나를 카드에 옮기는 법"을 맞춘다.
5. 이 파일의 commit과 날짜를 고친다.

이 폴더의 원본 파일을 직접 고치면 다음 갱신에서 사라진다. 고칠 것이 생기면 규칙
(`ui-mode.md`)으로 풀 수 있는지 먼저 본다.
