# 색상 체계

팔레트 원시 값은 `src/core/palette.css`의 `body.theme-dark`와 `body.theme-light`에 정의한다.

| `--homura-` 토큰 접미사 | Dark · Homura | Light · Madoka |
| --- | --- | --- |
| `background-primary` | `#15131C` | `#FAF6FA` |
| `background-secondary` | `#1B1724` | `#F1EBF4` |
| `background-tertiary` | `#242030` | `#E8DFED` |
| `text-normal` | `#E0DCE9` | `#302938` |
| `text-muted` | `#A79BB9` | `#706579` |
| `border` | `#393044` | `#DCD0E0` |
| `violet` | `#B49AD9` | `#69419A` |
| `rose` | `#F0A9C5` | `#AD386D` |
| `blue` | `#8AB9E5` | `#386C9C` |
| `gold` | `#E5C180` | `#946B24` |
| `crimson` | `#D77E91` | `#A23850` |
| `green` | `#A8CDB7` | `#376B4D` |

보라는 UI 상호작용, 내부 링크와 Foundation에 사용한다. 분홍은 본문 굵게와 Result에, 파랑은 외부 링크·인라인 코드·함수에 사용한다. 금색은 하이라이트·수치, 저채도 붉은색은 취소선·오류, 녹색은 문자열·성공에 사용한다. Reasoning은 본문색을 사용한다.

계열과 역할은 `--homura-accent`, `--homura-foundation`, `--homura-reasoning`, `--homura-result`와 같은 시맨틱 토큰을 거쳐 `--interactive-accent`, `--link-color`, `--code-keyword` 등 Obsidian 변수에 연결한다. Hover·선택 면과 테두리는 해당 색상을 투명색 또는 근접한 팔레트 색상과 혼합한다.

다크 코드의 키워드 `#B49AD9`, 함수 `#8AB9E5`, 타입 `#C4B5EA`, tactic `#F0A9C5`, 문자열 `#A8CDB7`, 숫자 `#E5C180`, 주석 `#81778E`, 연산자 `#CFC1E0`, 오류 `#D77E91`는 코드 표면 `#100E16`에서 사용한다. 라이트의 숫자와 하이라이트 전경색은 금색을 본문색과 혼합해 대비를 확보한다.

기본 바탕과 일반 본문의 대비는 다크 약 13.65:1, 라이트 약 13.09:1이다. 이 값은 CSS 색상 값에서 계산한 값으로, 플러그인 스타일이나 선택 영역 등 화면별 조합은 별도 점검 대상이다.
