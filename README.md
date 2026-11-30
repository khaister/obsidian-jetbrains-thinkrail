# JetBrains ThinkRail

An Obsidian theme that follows the design of [ThinkRail](https://github.com/JetBrains/thinkrail), the JetBrains IDE-style app.<sup>†</sup>

![JetBrains ThinkRail, light](docs/screenshot-light.png)

![JetBrains ThinkRail, dark](docs/screenshot-dark.png)

## Install

Install from the Obsidian community directory: [JetBrains ThinkRail](https://community.obsidian.md/themes/jetbrains-thinkrail).

## Releasing

Run `make release` from a clean `main` branch. The helper selects the next date-based version (`YYYY.MMDD.N`, starting at 1 each day), updates and commits `manifest.json`, creates an annotated tag without a `v` prefix, pushes `main` and the tag together, and publishes a GitHub release with the tagged `manifest.json` and `theme.css` attached. Leading zeroes in the month/day component are removed. Requires Git, Python 3 and an authenticated [GitHub CLI](https://cli.github.com/).

```sh
make release-dry-run
make release
make release ARGS="--version 2026.1118.1"
```

`--dry-run` uses local tags and does not change files or publish anything. Use `ARGS="--no-release"` to push without publishing, or `ARGS="--release-only 2026.1118.1"` to publish an existing tag using its original files. Run `./scripts/release.sh --help` for all options.

## Style Settings

Install [Style Settings](https://github.com/mgmeyers/obsidian-style-settings) plugin to configure the theme under Settings > Style Settings > JetBrains ThinkRail.

| Option | Type | Description |
| --- | --- | --- |
| Property lines | Dropdown | How the Properties block at the top of a note shows which value belongs to which name: hide lines (default), a solid or dotted line from each name to its value, or zebra striping across every other row. |
| Property line gap | Slider, 0 to 16px (default 2px) | Space on each side of the line. Applies to the solid and dotted options. |
| Velocity-style tables | Experimental toggle (off by default) | Full-width tables with muted headers, a strong header rule, vertical dividers and subtle alternating rows. Applies in Reading view and Live Preview. |
| Velocity-style lists | Experimental toggle (off by default) | Muted, rounded dashes for unordered list bullets in Reading view and Live Preview. |

The optional table and list styles are inspired by [Velocity by Floodlight](https://github.com/Gonzalo-D-Sales/obsidian-velocity), implemented with ThinkRail's colors. Enable either style independently.

## Colors

![JetBrains ThinkRail color palette, dark and light](docs/palette.svg)

The theme uses only the colors above, which come from ThinkRail's Dark and Light palettes. Tints, such as callout backgrounds and the enabled toggle track, are those colors at 10, 12, 20, 40 or 60 percent opacity, the same steps ThinkRail uses. The scrim behind modals and the shadows are black at a set opacity, as in ThinkRail.

| Role | Dark | Light |
| --- | --- | --- |
| Background | `#09090b` | `#ffffff` |
| Sidebar | `#101013` | `#fafafa` |
| Header | `#18181b` | `#f4f4f5` |
| Content | `#18181b` | `#e4e4e7` |
| Input | `#18181b` | `#f4f4f5` |
| Elevated (menus, popovers, modals) | `#09090b` | `#ffffff` |
| Hover | `#27272a` | `#d4d4d8` |
| Border | `#27272a` | `#e4e4e7` |
| Strong border | `#3f3f46` | `#d4d4d8` |
| Text | `#f4f4f5` | `#27272a` |
| Muted text | `#babac1` | `#52525b` |
| Hint text | `#71717a` | `#71717a` |
| Accent | `#8dff4f` | `#2a7314` |
| Accent hover | `#59d915` | `#59d915` |
| Accent fill (buttons) | `#8dff4f` | `#8dff4f` |
| Text on accent | `#0a0a0a` | `#000000` |
| Info | `#6ac8ff` | `#2265cf` |
| Success | `#41cb66` | `#167230` |
| Warning | `#ffd54b` | `#946300` |
| Danger | `#ff4b75` | `#d02533` |
| Danger hover | `#e04267` | `#b7212d` |
| Text on danger | `#0a0a0a` | `#ffffff` |
| Selection | `#6ac8ff26` | `#6b57ff38` |

Code syntax colors:

| Token | Dark | Light |
| --- | --- | --- |
| Text | `#e6edf3` | `#24292f` |
| Comment | `#8b949e` | `#6e7781` |
| Keyword | `#ff7b72` | `#cf222e` |
| String | `#a5d6ff` | `#0a3069` |
| Number | `#79c0ff` | `#0550ae` |
| Function | `#d2a8ff` | `#8250df` |
| Type | `#ffa657` | `#953800` |
| Tag | `#7ee787` | `#116329` |

ThinkRail's terminal (ANSI) colors are not used, since Obsidian has no terminal.

## Fonts

The theme uses ThinkRail's fonts, Geist for text and JetBrains Mono for code. To keep the size of the theme small, these fonts are not included out of the box. Install them on your system and the theme will pick them up (falls back to system fonts).

- [Geist on Google Fonts](https://fonts.google.com/specimen/Geist)
- [JetBrains Mono on Google Fonts](https://fonts.google.com/specimen/JetBrains+Mono)

### Recommended
Download the whole family from each page and install it with its italics. The theme uses weights 400 (Regular), 500 (Medium) and 600 (SemiBold), so install at least those. Make sure to restart Obsidian after installing.

On macOS you can install both with Homebrew instead:

```sh
brew install --cask font-jetbrains-mono
brew install --cask font-geist
```

---

<sup>† Unofficial and not affiliated with JetBrains.</sup>
