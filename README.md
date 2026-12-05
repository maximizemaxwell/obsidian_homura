# Homura

Homura is an Obsidian theme for everyday notes and academic work. It pairs a dark violet palette with a light rose palette, neutral Markdown emphasis, and local serif and monospaced fonts. You can use the complete general theme without academic notation, a special document layout, or any community plugin.

Homura styles the Markdown and interface Obsidian already renders. Optional `homura-*` callout types add academic colors using Obsidian's native callout syntax. Turning off Homura preserves the callout text and structure in Obsidian. Other Markdown applications may show these callouts as ordinary blockquotes.

## Install locally

Build the CSS and pass the path of an existing Vault to the installer.

```bash
./scripts/build.sh
./scripts/install.sh "/path/to/My Vault"
```

Select **Homura** under **Settings → Appearance → Themes** and choose Light or Dark under **Base color scheme**. The manifest targets Obsidian 1.10.6 or later. Desktop academic highlighting requires a modern installer with Chromium 118 or later, such as an Electron 28 or newer installer. See the local and manual installation instructions. [Installation](docs/INSTALLATION.md) · [Compatibility](docs/COMPATIBILITY.md)

## Optional academic tools

Use Obsidian's native callout syntax. Violet identifies foundations, neutral text identifies reasoning, and rose identifies results.

```markdown
> [!homura-def] [Def] Hilbert space
> **A Hilbert space is a complete inner product space.**
```

Statement mode colors the title, explicitly emphasized statements, and display equations directly inside the callout. The optional Style Settings plugin offers Title only and Full block. Add the `homura-academic` entry to a note's `cssclasses` property for wider, more generously spaced academic pages. [Academic environments](docs/ACADEMIC_ENVIRONMENTS.md)

The [examples](examples/) include a general Markdown showcase, an academic showcase, mathematical and quantum notes, a Lean and Typst syntax sample, and compatibility and stress cases. Copy the whole examples folder into a test Vault to retain the links and attachments.

## Develop

Modify the CSS modules in `src/` and rebuild `theme.css`. The build uses Bash and GNU Coreutils. The installed CSS needs only local fonts and Obsidian's own rendering engine.

```bash
./scripts/build.sh --check
python3 tests/check-contrast.py
```

Homura 0.2.0 is a development version. The CSS, release inputs, and representative color pairs have been checked locally. Actual Obsidian UI checks are listed in the compatibility guide. [Design](docs/DESIGN.md) · [Colors](docs/COLOR_SYSTEM.md) · [Publishing](docs/PUBLISHING.md) · [Changelog](CHANGELOG.md) · [MIT license](LICENSE)
