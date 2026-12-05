# Homura 설계

## 구성과 우선순위

- `src/core`는 다크·라이트 팔레트, 시맨틱 색상, 글꼴, 간격을 정의한다. 본문에는 STIX Two Text와 Libertinus Serif, 한글 글리프에는 Noto Serif KR와 Noto Serif CJK KR을 사용한다. 제목은 STIX Two Text를 우선한다. UI는 Inter와 Pretendard, 코드와 소스 수식은 Iosevka와 JetBrains Mono를 우선한다. STIX Two Math와 DejaVu Sans는 원시 수학 유니코드의 글리프 대체용이다.
- `src/editor`는 제목·강조·MathJax 래퍼·코드·Callout·목록·표·링크·속성을 맡는다. 제목의 실제 텍스트에는 수준별 색과 크기를, `#` 기호에는 옅은 본문색을 사용한다. H1에는 얇은 하단선을 더한다. 굵기 650은 글꼴의 제공 범위에 맞춰 브라우저가 렌더링한다.
- `src/workspace`는 탐색기, 검색, 사이드바, 탭, 그래프, 스크롤바, 상태 표시줄, 체크박스, 선택 영역, 명령 팔레트, 모달과 설정 화면, 툴팁의 공용 UI 변수를 연결한다. 키보드로 선택할 수 있는 요소에는 보라색 포커스 윤곽을 둔다.
- `src/settings.css`는 Style Settings용 YAML 주석을 제공한다. 설치된 플러그인이 없을 때 CSS의 Statement 기본값이 적용된다.

CSS의 주요 연결점은 Obsidian이 제공하는 변수다. 공식 변수로 표현할 수 없는 제목 구분선, 학술 Callout, 일부 구문 토큰, 하위 목록 마커, 디스플레이 수식 오버플로에 한해 구조 선택자를 쓴다. 편집 이벤트, 키 매핑과 Vim 동작은 Obsidian이 처리한다. [테마 제작 문서](https://docs.obsidian.md/Themes/App%20themes/Build%20a%20theme) · [CSS 변수 레퍼런스](https://github.com/obsidianmd/obsidian-developer-docs/blob/main/en/Reference/CSS%20variables/CSS%20variables.md)

## 학술 환경과 수식

학술 Callout은 지정된 식별자만 매치한다. 접기 토글과 Markdown 내용은 기본 Obsidian 구조를 사용한다. 제목과 본문의 스타일을 해당 요소에 직접 지정해 중첩된 기본 Callout이 자체 아이콘, 배경과 여백을 사용할 수 있게 한다. 중첩된 학술 Callout은 자기 식별자의 의미 색상을 사용한다.

| 모드 | 제목 | 일반 본문 및 수식 | Markdown의 굵게·기울임·하이라이트 |
| --- | --- | --- | --- |
| Title only | 계열 | 본문색 | 본문색, 서식 모양 유지 |
| Statement (기본) | 계열 | 본문색 | 계열, 강조 안의 인라인 수식 포함 |
| Full block | 계열 | 계열 | 계열 |

Full block에서 fenced code는 문법색을 유지한다. 링크에는 탐색용 색상이 유지되며, 제목과 표도 계열 색상을 적용한다. MathJax의 글꼴 및 수식 내부 배치 규칙을 그대로 사용하며, 바깥 컨테이너에서 넓은 수식의 가로 스크롤을 맡는다. Reading View는 코드 블록마다, 편집 화면은 CodeMirror 스크롤 영역에서 긴 코드 줄을 스크롤한다. Live Preview의 활성 줄에서는 Obsidian이 편집용 원문을 표시할 수 있다.

## Obsidian 화면 점검

예제 노트를 임시 Vault에 복사해 아래를 확인한다.

1. Light와 Dark 각각에서 Reading View와 Live Preview를 열고 H1–H6, 본문, 목록 3단계, 번호, 표, 태그, 링크, 체크박스, 속성을 확인한다. Source Mode에서 `#` 표시와 fenced code의 원문을 확인한다.
2. Mathematics의 Callout 23종과 접힌 Solution을 확인한다. Statement에서 일반 본문, 강조 문장, 제목을 비교하고 Style Settings가 있으면 Title only와 Full block도 확인한다. 중첩된 Tip의 기본 아이콘과 여백을 검사한다.
3. Mathematics와 Quantum Information에서 행렬, Dirac 표기, 복소수, 수반, 텐서곱, 적분·합, 정렬, 엔트로피, 교환자를 확인한다. 좁은 패널에서 긴 수식의 처음과 끝에 모두 접근할 수 있는지 확인한다.
4. Lean and Typst의 각 fence를 열어 유니코드, 들여쓰기, 토큰과 긴 Python 줄을 살핀다. 마지막 문자가 Reading View와 편집 화면에서 가로 스크롤로 보이는지 확인한다.
5. 사이드바·검색·명령 팔레트·그래프·설정에서 선택 및 포커스를 점검한다. Vim 모드의 normal, insert, visual 모드에서 이동과 선택을 시도한다.

앱 UI에서의 위 절차는 실행 환경 제약으로 미검증 상태다. Obsidian 1.15.1에 포함된 기본 CSS와 비교하고 CSS 파싱·설치 검증을 수행했다.
