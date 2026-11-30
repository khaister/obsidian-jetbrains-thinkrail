#!/usr/bin/env python3
"""Render docs/palette.svg, the swatch sheet shown in the README, from the --tr-* tokens in theme.css.

Run it after changing a palette value: python3 scripts/palette.py
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CSS = (ROOT / "theme.css").read_text()

UI = [
    ("Background", "background"),
    ("Sidebar", "sidebar"),
    ("Header", "header"),
    ("Content", "content"),
    ("Input", "input"),
    ("Elevated", "elevated"),
    ("Hover", "hover"),
    ("Border", "border"),
    ("Strong border", "border-strong"),
    ("Text", "text"),
    ("Muted text", "muted"),
    ("Hint text", "hint"),
    ("Accent", "accent"),
    ("Accent hover", "accent-hover"),
    ("Accent fill", "accent-solid"),
    ("Text on accent", "on-accent"),
    ("Info", "info"),
    ("Success", "success"),
    ("Warning", "warning"),
    ("Danger", "danger"),
    ("Danger hover", "danger-hover"),
    ("Text on danger", "on-danger"),
    ("Selection", "selection"),
]
SYNTAX = [
    ("Code text", "syn-fg"),
    ("Comment", "syn-comment"),
    ("Keyword", "syn-keyword"),
    ("String", "syn-string"),
    ("Number", "syn-number"),
    ("Function", "syn-function"),
    ("Type", "syn-type"),
    ("Tag", "syn-tag"),
]

COLS, TILE_W, TILE_H, GAP_X, GAP_Y, PAD = 4, 118, 46, 14, 14, 28
LABEL_H = 38  # room under a tile for the role name and the hex
ROW_H = TILE_H + LABEL_H + GAP_Y
PANEL_W = PAD * 2 + COLS * TILE_W + (COLS - 1) * GAP_X
SANS = "Geist, -apple-system, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "'JetBrains Mono', ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"


def tokens(selector: str) -> dict:
    block = CSS[CSS.index(selector + " {"):]
    block = block[: block.index("\n}")]
    out = {}
    for name, value in re.findall(r"--tr-([a-z-]+):\s*([^;]+);", block):
        out[name] = value.strip()
    return out


def to_hex(value: str) -> str:
    """Return #rrggbb or #rrggbbaa for a hex or rgba() value."""
    m = re.fullmatch(r"rgba\((\d+),\s*(\d+),\s*(\d+),\s*([\d.]+)\)", value)
    if m:
        r, g, b = (int(x) for x in m.groups()[:3])
        return "#%02x%02x%02x%02x" % (r, g, b, round(float(m.group(4)) * 255))
    return value.lower()


def split(hex_value: str):
    h = hex_value.lstrip("#")
    rgb = "#" + h[:6]
    alpha = int(h[6:8], 16) / 255 if len(h) == 8 else 1.0
    return rgb, alpha


def luminance(rgb: str) -> float:
    def lin(c):
        c /= 255
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = (int(rgb[i:i + 2], 16) for i in (1, 3, 5))
    return 0.2126 * lin(r) + 0.7152 * lin(g) + 0.0722 * lin(b)


def panel(title: str, t: dict, x0: int) -> tuple:
    bg, text, muted, strong = (to_hex(t[k]) for k in ("background", "text", "muted", "border-strong"))
    parts = []
    y = PAD + 22
    parts.append(f'<text x="{x0 + PAD}" y="{y}" font-family="{SANS}" font-size="20" font-weight="600" fill="{text}">{title}</text>')
    y += 22

    def tiles(items, y):
        for i, (label, key) in enumerate(items):
            col, row = i % COLS, i // COLS
            x = x0 + PAD + col * (TILE_W + GAP_X)
            ty = y + row * ROW_H
            hex_value = to_hex(t[key])
            rgb, alpha = split(hex_value)
            parts.append(f'<rect x="{x}" y="{ty}" width="{TILE_W}" height="{TILE_H}" rx="6" fill="{rgb}" fill-opacity="{alpha:.3f}" stroke="{strong}" stroke-width="1"/>')
            parts.append(f'<text x="{x}" y="{ty + TILE_H + 16}" font-family="{SANS}" font-size="12.5" fill="{text}">{label}</text>')
            parts.append(f'<text x="{x}" y="{ty + TILE_H + 31}" font-family="{MONO}" font-size="11.5" fill="{muted}">{hex_value}</text>')
        return y + ((len(items) + COLS - 1) // COLS) * ROW_H

    y = tiles(UI, y)
    y += 6
    parts.append(f'<text x="{x0 + PAD}" y="{y + 14}" font-family="{SANS}" font-size="14" font-weight="600" fill="{text}">Code syntax</text>')
    y = tiles(SYNTAX, y + 26)
    return bg, "\n".join(parts), y + PAD - GAP_Y


def main():
    dark, light = tokens(".theme-dark"), tokens(".theme-light")
    d_bg, d_svg, d_h = panel("Dark", dark, 0)
    l_bg, l_svg, l_h = panel("Light", light, PANEL_W)
    height = max(d_h, l_h)
    width = PANEL_W * 2
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="JetBrains ThinkRail color palette, dark and light">
<rect x="0" y="0" width="{PANEL_W}" height="{height}" fill="{d_bg}"/>
<rect x="{PANEL_W}" y="0" width="{PANEL_W}" height="{height}" fill="{l_bg}"/>
{d_svg}
{l_svg}
</svg>
"""
    out = ROOT / "docs" / "palette.svg"
    out.write_text(svg)
    print(f"wrote {out.relative_to(ROOT)} ({width}x{height})")


if __name__ == "__main__":
    main()
