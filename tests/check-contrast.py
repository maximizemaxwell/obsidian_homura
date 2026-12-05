"""Check representative WCAG AA text pairs in the Homura palette."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
SOURCES = (
    "core/palette.css",
    "core/tokens.css",
    "markdown/links.css",
    "markdown/code.css",
    "academic/semantic-colors.css",
)
VAR = r"var\((--[\w-]+)\)"
MIX = re.compile(rf"color-mix\(in srgb, {VAR} (\d+)%, (?:{VAR}|(transparent))\)")


def declarations(mode):
    tokens = {}
    for filename in SOURCES:
        source = (ROOT / "src" / filename).read_text()
        for selector, block in re.findall(r"([^{}]+)\{([^{}]+)\}", source):
            if selector.strip() in {"body", f"body.theme-{mode}", "body:is(.theme-dark, .theme-light)"}:
                tokens.update(re.findall(r"(--[\w-]+):\s*([^;]+);", block))
    return tokens


def resolve(token, tokens):
    value = tokens[token]
    if re.fullmatch(r"#[0-9a-fA-F]{6}", value):
        return tuple(int(value[i:i + 2], 16) / 255 for i in (1, 3, 5)) + (1.0,)
    if reference := re.fullmatch(VAR, value):
        return resolve(reference[1], tokens)
    if mix := MIX.fullmatch(value):
        first = resolve(mix[1], tokens)
        if mix[4]:
            return first[:3] + (first[3] * int(mix[2]) / 100,)
        second = resolve(mix[3], tokens)
        fraction = int(mix[2]) / 100
        return tuple(a * fraction + b * (1 - fraction) for a, b in zip(first, second))
    raise ValueError(f"Unsupported value for {token}: {value}")


def over(foreground, background):
    alpha = foreground[3]
    return tuple(a * alpha + b * (1 - alpha) for a, b in zip(foreground[:3], background[:3]))


def luminance(rgb):
    linear = (c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb)
    return sum(channel * weight for channel, weight in zip(linear, (0.2126, 0.7152, 0.0722)))


def contrast(first, second):
    low, high = sorted((luminance(first), luminance(second)))
    return (high + 0.05) / (low + 0.05)


def main():
    pairs = (
        ("Body", "--text-normal", "--background-primary"),
        ("Bold", "--homura-bold", "--background-primary"),
        ("Italic", "--homura-italic", "--background-primary"),
        ("Strikethrough", "--homura-strike", "--background-primary"),
        ("Highlight", "--homura-highlight-ink", "--text-highlight-bg"),
        ("Foundation", "--homura-foundation", "--background-primary"),
        ("Reasoning", "--homura-reasoning", "--background-primary"),
        ("Result", "--homura-result", "--background-primary"),
        ("Internal link", "--link-color", "--background-primary"),
        ("External link", "--link-external-color", "--background-primary"),
        ("Unresolved link", "--link-unresolved-color", "--background-primary"),
        ("Inline code", "--code-function", "--code-background"),
        ("Code comment", "--code-comment", "--code-background"),
        ("Code number", "--code-value", "--code-background"),
        ("Error", "--text-error", "--background-primary"),
    )
    failures = []
    for mode in ("dark", "light"):
        tokens = declarations(mode)
        canvas = resolve("--background-primary", tokens)
        for label, foreground, background in pairs:
            ink = resolve(foreground, tokens)
            surface = over(resolve(background, tokens), canvas)
            ratio = contrast(over(ink, surface), surface)
            print(f"{mode:5} {label:16} {ratio:5.2f}:1")
            if ratio < 4.5:
                failures.append(f"{mode} {label}")
    if failures:
        raise SystemExit("Below 4.5:1: " + ", ".join(failures))


if __name__ == "__main__":
    main()
