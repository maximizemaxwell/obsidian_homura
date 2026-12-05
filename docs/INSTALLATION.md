# Local installation

Use an existing Vault directory and run the scripts from the project root. The Linux scripts use Bash, GNU Coreutils, and util-linux `flock`.

```bash
./scripts/build.sh
./scripts/install.sh "$HOME/Documents/My Vault"
```

The installer creates `.obsidian/themes/Homura/` as needed and installs `theme.css` and `manifest.json` there. Run it again to update those files. The theme is enabled from **Settings → Appearance → Themes → Homura**. Restart Obsidian if a new manifest has not been picked up. Pick Light or Dark under **Base color scheme**. [Official local theme setup](https://docs.obsidian.md/themes/build)

For a custom Vault configuration directory or an OS without the Linux installer tools, copy the two files manually to `themes/Homura/` under the Vault's configuration directory. No npm install is required for the build or for the theme.

## Symlink a development checkout

For a new linked installation, create the destination and link both files from the checkout. Replace the two sample paths with your checkout and Vault.

```bash
THEME="/path/to/homura-obsidian"
VAULT="/path/to/My Vault"
DEST="$VAULT/.obsidian/themes/Homura"

mkdir -p "$DEST"
ln -s "$THEME/theme.css" "$DEST/theme.css"
ln -s "$THEME/manifest.json" "$DEST/manifest.json"
```

For an existing linked installation, run `"$THEME/scripts/build.sh"` to update the CSS. A build replaces the CSS at the same path, so both links remain in place. If Obsidian still shows cached styles or manifest data, reapply Homura or restart the app. The copy installer rejects existing symlink destinations, so use the build command for linked updates.

## Appearance and removal

Enable **Editor → Readable line length** to use the theme's widths. Obsidian uses your locally installed fonts and system alternatives. The optional `homura-academic` frontmatter class and Style Settings controls are explained separately. [Academic environments](ACADEMIC_ENVIRONMENTS.md) · [Compatibility](COMPATIBILITY.md)

To remove Homura, select another theme and delete its two files from the Homura theme folder. Your notes and their Obsidian callout structure stay in the Vault.
