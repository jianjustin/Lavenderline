# Lavenderline

English · [简体中文](README.zh-CN.md)

Lavenderline is an Obsidian theme with neutral surfaces, lavender accents and a compact file explorer. Its design draws on [shadcn/ui](https://ui.shadcn.com/) and the [Things theme for Obsidian](https://github.com/colineckert/obsidian-things).

## Features

- **Light and dark palettes** with lavender highlights for links, active items and keyboard focus.
- **Compact desktop navigation** with a highlighted active tab, Lucide icons for folders and file types, and a scrollable status bar in narrow windows.
- **Reading view and Live Preview styling** for headings, tags, tables and callouts. Nested bullets change shape by depth, and long code lines can scroll horizontally.
- **Eight task states** with distinct icons for custom markers and independent styling for nested tasks.
- **Optional customization** for accent color, corner radius and note font size through Style Settings.
- **Offline operation** with bundled icons and system fonts.

## Install

The theme manifest specifies Obsidian 1.5.0 as the minimum version.

1. Download `theme.css` and `manifest.json` from [GitHub Releases](https://github.com/jianjustin/Lavenderline/releases/latest).
2. Create `<vault>/.obsidian/themes/Lavenderline/` and put both files directly in that folder.
3. In Obsidian, open **Settings → Appearance → Themes** and select **Lavenderline**.

To update, replace both files with those from the new release. To switch back, select your previous theme in the same settings menu.

## Customize

Open **Settings → Style Settings → Lavenderline** to set the accent color (default `#8b7cf6`), corner radius (default `6px`) and note font size (default `15px`). These controls are available through the optional [Style Settings plugin](https://github.com/mgmeyers/obsidian-style-settings).

Enable **Settings → Editor → Readable line length** for a maximum content width of `720px`. Long code lines scroll inside the code block in Reading view and with the editor in Live Preview.

## Files and outlines

Expanded and collapsed folders have different Lucide icons. File icons follow the filename suffix, including compound suffixes like `.excalidraw.md`. The theme distinguishes notes, Canvas, Bases, drawings, PDFs, images, audio, video, web pages, ebooks, documents, spreadsheets, presentations, archives, code and data. Unrecognized files get a plain file icon. Obsidian controls which files appear in the explorer.

In Reading view and Live Preview, nested bullets progress from solid dots to rings to small squares. Parent items get extra spacing above and long links wrap inside the list. Raw Source mode keeps its Markdown markers.

## Task icons

Use these Markdown markers to display task states. Obsidian and installed plugins control checkbox behavior and completion counts.

| Markdown | Meaning |
| --- | --- |
| `- [ ]` | Open |
| `- [x]` or `- [X]` | Done |
| `- [/]` | In progress |
| `- [!]` | Important |
| `- [>]` | Deferred |
| `- [?]` | Question |
| `- [*]` | Starred |
| `- [-]` | Cancelled |

Other markers keep Obsidian's default appearance. Custom states are visible in Reading view and Live Preview when the checkbox is rendered.

## Icons and development

Toolbars use Obsidian's bundled Lucide icons. File, folder and task masks are URL-encoded SVGs from [lucide-static 0.468.0](https://www.npmjs.com/package/lucide-static/v/0.468.0) with the original geometry. The ISC and MIT notices are included in `theme.css`. No build step or runtime dependency is required.

Run the rendering tests with Python 3.10+ in a virtual environment.

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install playwright
python -m playwright install chromium
python -m unittest discover -s tests
```

To use an installed Google Chrome instead of downloading Chromium, skip the browser install and run `CHROME_CHANNEL=chrome python -m unittest discover -s tests`. The tests exercise representative markup. Check both view modes in Obsidian when changing host selectors.
