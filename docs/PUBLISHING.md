# Future distribution

The proposed public repository is `maximizemaxwell/obsidian-homura`, the theme name is **Homura**, the author in the manifest is **maximizemaxwell**, and the project carries the MIT license. The current local `origin` still points to the previously supplied `maximizemaxwell/obsidian_homura` address. Confirm the intended GitHub repository address before changing the remote.

## Before an approved release

1. Check **Homura** for conflicts in the current Obsidian Community directory and confirm ownership, attribution, and the MIT licensing of everything being shipped. The name must be unique. [Community themes directory](https://community.obsidian.md/themes) · [Manifest rules](https://docs.obsidian.md/manifest)
2. Complete the [manual compatibility checks](COMPATIBILITY.md) and capture a real Obsidian screenshot, preferably 512×288, suitable for the directory. Save it in the source repository. The example attachments are test fixtures.
3. Set the same unused `x.y.z` version in `manifest.json` and `package.json`, update the changelog, build `theme.css`, and commit the generated file. Run `./scripts/build.sh --check` and `python3 tests/check-contrast.py` locally.
4. Once authorized to publish, confirm the intended public repository and default branch, publish the release commit there, and push the matching numeric tag, for example `0.2.0` with no `v` prefix. The version in this document is a development milestone. Use the first version that passes the publication checks.
5. Open the resulting GitHub release and confirm that `manifest.json` and `theme.css` are attached as files. Obsidian resolves installation assets from the release whose tag matches the manifest on the default branch. [Submit your theme](https://docs.obsidian.md/Themes/App%20themes/Submit%20your%20theme)

The tag-triggered [release workflow](../.github/workflows/release.yml) validates the versions, checks the committed CSS against a fresh build, runs the palette regression check, and uses GitHub CLI to create the release from the existing tag. Its shell checks can be run locally without publishing. If a release already exists for the version, inspect it before retrying the workflow. [GitHub CLI release command](https://cli.github.com/manual/gh_release_create)

## First directory submission

Once separately authorized to submit, sign in to the Obsidian Community directory with an Obsidian account, link GitHub, and add the theme. Provide the repository URL, owner, relative screenshot path, and both supported modes. Address the directory's review feedback before publishing the listing. Future published versions are picked up from GitHub after the initial listing. [Directory submission setup](https://docs.obsidian.md/community-directory/set-up-and-claim) · [Developer policies](https://docs.obsidian.md/community-directory/developer-policies)
