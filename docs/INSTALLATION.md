# 설치 및 업데이트

## 스크립트 사용

Arch Linux 또는 EndeavourOS에서 이 프로젝트 디렉터리를 연다. 빌드와 설치에 Bash, GNU Coreutils, util-linux의 `flock`을 사용한다.

```bash
./scripts/build.sh
./scripts/install.sh "$HOME/Documents/My Vault"
```

Vault 경로는 이미 존재하는 디렉터리여야 한다. 스크립트는 필요하면 `.obsidian/themes/Homura/`를 만들고 `theme.css`와 `manifest.json`을 설치한다. 재실행하면 같은 두 파일을 업데이트한다. 기본 `.obsidian` 경로 또는 대상 파일이 심볼릭 링크인 Vault와 사용자 지정 환경설정 폴더를 쓰는 Vault는 수동 설치 절차를 사용한다.

Obsidian의 **Settings → Appearance → Themes**에서 **Homura**를 선택한다. 목록에 테마가 아직 보이지 않으면 Obsidian을 다시 시작한다. **Base color scheme**에서 라이트와 다크를 고르고, **Settings → Editor → Readable line length**에서 850px 읽기 너비를 활성화한다.

## 수동 설치 및 제거

1. Vault의 현재 환경설정 폴더에서 `themes/Homura/`를 만든다. 기본 환경설정 폴더는 `.obsidian`이다.
2. 이 프로젝트의 `theme.css`와 `manifest.json`을 해당 폴더에 복사한다.
3. 제거하려면 Appearance에서 다른 테마를 선택한 뒤 Homura 폴더의 두 파일을 지운다. 폴더가 비어 있으면 폴더도 지울 수 있다.

글꼴은 운영체제에 설치된 이름으로 선택된다. 시스템에 STIX Two Text, Noto Serif KR 또는 Noto Serif CJK KR, Iosevka, Inter가 있으면 테마의 첫 번째 후보를 사용할 수 있다. 앱 Appearance에서 사용자 글꼴을 지정한 경우 그 설정이 우선한다. 기본 Statement 모드는 설치 직후 적용된다. [Obsidian 테마 제작·활성화 문서](https://docs.obsidian.md/Themes/App%20themes/Build%20a%20theme)
