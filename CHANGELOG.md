# Changelog

## Unreleased

- Prefer STIX Two Text for headings and English prose on screen and in PDF exports, with STIX Two Math available for directly typed Unicode math symbols.
- Prefer Iosevka for inline code and code blocks in notes.

## 0.2.0

- Reserve `homura-*` for academic callouts, and keep general bold and strikethrough neutral.
- Scope highlighting to the current academic callout, distinguish primary display math in Statement mode, and add the optional `homura-academic` page layout.
- Separate rendered Markdown and CodeMirror presentation. Let MathJax manage its internal layout and CodeMirror manage its own line wrapping.
- Add compatibility and stress examples, a check of 30 representative contrast pairs, and a tag-triggered release workflow with publication guidance.

## 0.1.0

- Homura dark and Madoka light palettes with academic typography and workspace accents.
- Twenty-three academic callout identifiers and three highlighting modes with optional Style Settings.
- Markdown, MathJax and code styling, plus four example notes.
- Dependency-free CSS build, Vault installer and design documentation.
