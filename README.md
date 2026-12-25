# Lavenderline

A light and dark Obsidian theme with neutral surfaces, lavender highlights and a compact file tree. Inspired by [shadcn/ui](https://ui.shadcn.com/) and the task list design of [Things](https://github.com/colineckert/obsidian-things).

## Install

1. Create `<vault>/.obsidian/themes/Lavenderline/` and copy `theme.css` and `manifest.json` into it.
2. In **Settings → Appearance → Themes**, select **Lavenderline**. Switch back to your previous theme to undo.

The theme works offline. The optional [Style Settings](https://github.com/mgmeyers/obsidian-style-settings) plugin exposes the accent, corner radius and note font size. The default note size is 15px. Enable **Readable line length** for a 720px writing column. Long code lines scroll inside the code block in Reading view and with the editor in Live Preview.

## Files and outlines

Expanded and collapsed folders have different Lucide icons. Files use their final extension, including compound names like `.excalidraw.md`. The theme distinguishes notes, Canvas, Bases, drawings, PDF, images, audio, video, web pages, ebooks, documents, spreadsheets, presentations, archives, code and data. Unrecognized files get a plain file icon. Obsidian controls which files are visible.

In Reading view and Live Preview, nested bullets progress from solid dots to rings to small squares. Parent items are emphasized and long links wrap inside the list. Raw Source mode keeps its Markdown markers.

## Task icons

Type a marker in Markdown to set its meaning. These are visual styles only. Obsidian and other plugins determine how checkbox clicks and completion counts work.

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
