# Publishing Homura

Homura's first public release is version `0.3.0`. The release repository is [maximizemaxwell/obsidian_homura](https://github.com/maximizemaxwell/obsidian_homura). The manifest identifies **maximizemaxwell** as the author, and the theme is distributed under the [MIT license](../LICENSE).

## Prepare the release

1. Verify the public repository, its default branch, and the availability of the theme name. Review the screenshot and repository history for information intended to stay private. [Community Themes](https://community.obsidian.md/themes) · [Manifest rules](https://docs.obsidian.md/manifest) · [Developer policies](https://docs.obsidian.md/community-directory/developer-policies)
2. Set the same unused `x.y.z` version in `manifest.json` and `package.json`. Update the changelog, run the build, and review the compatibility checklist for the app surfaces you intend to verify. [Changelog](../CHANGELOG.md) · [Compatibility checklist](COMPATIBILITY.md)
3. Run the local checks from the repository root.

   ```bash
   ./scripts/build.sh
   ./scripts/build.sh --check
   python3 tests/check-contrast.py
   ```

4. Commit the release files, including the generated `theme.css`, and push the release commit to the public repository's default branch. From that commit, create and push the matching numeric tag.

   ```bash
   git tag 0.3.0
   git push origin refs/tags/0.3.0
   ```

5. Check the GitHub Actions run and open the resulting release. Verify that `manifest.json` and `theme.css` appear as individual release assets. Obsidian reads the manifest from the default branch and downloads the theme assets from the release whose tag matches that manifest version. [Submit your theme](https://docs.obsidian.md/Themes/App%20themes/Submit%20your%20theme)

The [release workflow](../.github/workflows/release.yml) runs on numeric tag pushes. It verifies that both version files match the tag, checks the committed CSS against a fresh build, runs the contrast test, and asks GitHub CLI to publish the release with both files attached. If a release already exists for the tag, inspect its assets before retrying the workflow. [GitHub CLI release command](https://cli.github.com/manual/gh_release_create)

## Submit to the Community Directory

Sign in to the Obsidian Community Directory with an Obsidian account and connect the GitHub account that owns the repository. Open **Themes → Add theme** and enter the following details. [Directory setup](https://docs.obsidian.md/community-directory/set-up-and-claim)

| Field | Value |
| --- | --- |
| GitHub repository URL | https://github.com/maximizemaxwell/obsidian_homura |
| Owner | Your linked Community profile for `maximizemaxwell` |
| Screenshot path | [`screenshots/screenshot.png`](../screenshots/screenshot.png) (512 × 288 px) |
| Supported modes | Dark and Light |

The directory reads **Homura** and version **0.3.0** from the default-branch manifest. Accept the developer policies and maintenance commitment, submit the theme, and resolve any automated review errors. Select **Publish** in the directory when the listing is ready. Subsequent updates use GitHub releases after the initial listing. [Submit your theme](https://docs.obsidian.md/Themes/App%20themes/Submit%20your%20theme) · [Developer policies](https://docs.obsidian.md/community-directory/developer-policies)
