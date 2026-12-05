# Homura

Homura는 수학, 수리물리학, 양자정보, 양자혼돈, Lean 4, Typst를 위한 Obsidian 데스크톱 테마다. 다크 모드는 검정과 보라, 은백색을 중심으로 구성하고, 라이트 모드는 옅은 분홍빛 바탕과 짙은 보라색을 사용한다. 이미지나 외부 글꼴 다운로드 없이 동작한다.

## 빌드 및 설치

Arch Linux와 EndeavourOS에서는 Bash, GNU Coreutils, util-linux의 `flock`을 사용한다. npm은 선택 사항이다.

```bash
./scripts/build.sh
./scripts/install.sh "/path/to/My Vault"
```

Obsidian에서 **Settings → Appearance → Themes → Homura**를 선택한다. **Base color scheme**에서 Light와 Dark를 바꿀 수 있다. 명세의 최소 앱 버전은 **1.10.6**이다. 수동 설치와 제거 절차는 [설치 문서](docs/INSTALLATION.md)에 있다.

```bash
npm run build  # ./scripts/build.sh와 동일
npm run check  # 생성된 theme.css가 현재 소스와 일치하는지 검사
```

CSS 수정은 `src/`에서 시작하고 다시 빌드한다. 배포용 `theme.css`에는 모든 모듈이 포함된다.

## 학술 Callout

```markdown
> [!def] [Def] Hilbert Space
> **A complete inner product space.**
>
> Additional explanation.

> [!thm] [Thm] Cauchy–Schwarz Inequality
> $$
> |\langle x,y\rangle|^2 \leq \|x\|^2\|y\|^2
> $$

> [!pf] [Pf]
> Proof of the theorem.
>
> □
```

| 계열 | 의미 색상 | 식별자 |
| --- | --- | --- |
| Foundation | 보라 | `def`, `ax`, `asm`, `not`, `conv`, `ex` |
| Reasoning | 본문 전경색 | `pf`, `der`, `calc`, `rmk`, `int`, `eg`, `cex`, `sol`, `exp` |
| Result | 분홍 | `thm`, `lem`, `prop`, `cor`, `clm`, `conj`, `ans`, `res` |

기본 **Statement**는 제목과 본문에서 굵게, 기울임, 하이라이트로 표시한 진술에 계열 색상을 적용한다. 선택형 플러그인 Style Settings의 **Homura → Academic highlighting**에서 **Title only** 또는 **Full block**으로 바꿀 수 있다. Full block은 일반 본문과 수식까지 계열 색상을 적용하며 링크와 fenced code는 탐색 및 문법 색상을 유지한다. [Style Settings](https://github.com/community-archive/obsidian-style-settings)

`[Def]`처럼 일반 문장에 적은 표기는 텍스트로 남는다. 의미 색상은 `> [!def]` 같은 Obsidian Callout 식별자로 지정한다. Source Mode에서는 텍스트와 Markdown 표식이 보이며, 학술 Callout의 렌더링과 의미 모드는 Reading View 및 Live Preview에 적용된다. [Obsidian Callouts](https://obsidian.md/help/callouts)

## 코드와 수식 지원 범위

- Obsidian은 Reading View와 편집 화면에서 서로 다른 구문 분석기를 사용한다. Lean, Typst, Python, R, Rust, LaTeX, Bash, JSON, Markdown 예제를 제공하며 색상은 각 화면에서 실제로 생성한 토큰을 따른다. Lean이나 Typst grammar가 없는 환경에서는 일반 코드로 표시될 수 있다. tactic·type·error 색은 해당 토큰 클래스가 제공될 때 적용된다. [Obsidian Code CSS variables](https://github.com/obsidianmd/obsidian-developer-docs/blob/main/en/Reference/CSS%20variables/Editor/Code.md)
- 인라인 `$…$`와 디스플레이 `$$…$$`는 Obsidian의 MathJax가 렌더링한다. 글꼴은 MathJax에서 관리한다. 소스의 수학 유니코드는 설치된 모노스페이스 및 수학 글꼴에서 글리프를 찾는다.
- 테마 적용 전 Obsidian의 본문 기본값 16px을 기준으로 본문을 17px로 표시한다. 사용자가 본문 크기를 조정하면 설정값에 1px을 더해 반영한다. 850px 너비는 Obsidian의 **Readable line length**를 켰을 때 적용된다.

## 예제와 확인 범위

[예제 폴더](examples/)의 노트 4개로 제목·표·속성, 학술 Callout 23종, 긴 수식, 양자정보 표기, 9개 코드 언어를 확인할 수 있다. 화면별 점검 순서는 [디자인 문서](docs/DESIGN.md)에 있다.

CSS를 PostCSS와 tinycss2로 파싱했고, 배포본 일치 여부와 임시 Vault 설치를 확인했다. 설치된 Obsidian 1.15.1은 현재 실행 환경에서 Electron 초기화가 차단됐다. 앱 화면, Vim 키 입력, MathJax의 실제 스크롤, 언어별 토큰 및 Style Settings UI는 직접 확인하지 못했다.

[색상 체계](docs/COLOR_SYSTEM.md) · [설계](docs/DESIGN.md) · [설치](docs/INSTALLATION.md) · [변경 기록](CHANGELOG.md)
