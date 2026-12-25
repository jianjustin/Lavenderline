"""Render representative Obsidian elements in Chromium, without opening a vault."""

import os
import unittest
from pathlib import Path

from playwright.sync_api import sync_playwright

CSS = (Path(__file__).resolve().parents[1] / 'theme.css').read_text()


def luminance(rgb):
    values = [c / 255 for c in rgb]
    assert len(values) == 3, rgb
    return sum(w * (v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4)
               for w, v in zip((.2126, .7152, .0722), values, strict=True))


class Theme(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        pw = sync_playwright().start()
        cls.addClassCleanup(pw.stop)
        browser = pw.chromium.launch(channel=os.getenv('CHROME_CHANNEL'))
        cls.addClassCleanup(browser.close)
        cls.page = browser.new_page(viewport={'width': 340, 'height': 600})

    def render(self, html, mode='light'):
        self.page.set_content(f'<body class="theme-{mode}">{html}</body>')
        self.page.add_style_tag(content=CSS)

    def style(self, selector, prop, pseudo=None):
        return self.page.locator(selector).evaluate(
            '(el, [prop, pseudo]) => getComputedStyle(el, pseudo).getPropertyValue(prop)',
            [prop, pseudo])

    def icon(self, selector, pseudo):
        url = self.style(selector, 'mask-image', pseudo)
        self.assertTrue(url.startswith('url("data:image/svg+xml,'), selector)
        return self.page.evaluate('''async url => {
            const image = new Image();
            image.src = url;
            await image.decode();
            const svg = new DOMParser().parseFromString(decodeURIComponent(url.split(',')[1]), 'image/svg+xml');
            return svg.documentElement.classList[1];
        }''', url[5:-2])

    def test_tree_icons_follow_folder_state(self):
        self.render('''<div class="nav-folder"><div class="nav-folder-title" data-path="Notes">
            <div class="nav-folder-title-content">Notes</div></div></div>
            <div class="nav-file-title" data-path="A.md"><div class="nav-file-title-content">A</div></div>''')
        self.assertEqual(int(self.style('.nav-folder-title-content', 'font-weight')), 400)
        self.assertEqual(self.icon('.nav-folder-title-content', '::before'), 'lucide-folder-open')
        self.page.locator('.nav-folder').evaluate("el => el.classList.add('is-collapsed')")
        self.assertEqual(self.icon('.nav-folder-title-content', '::before'), 'lucide-folder-closed')
        self.assertEqual(self.icon('.nav-file-title-content', '::before'), 'lucide-file-text')

    def test_file_icons_match_the_final_extension(self):
        files = {
            '笔记.MD': 'file-text', '画板.canvas': 'layout-dashboard', '资料.base': 'database',
            '文档.Pdf': 'file-type', '封面.PNG': 'file-image', '录音.m4a': 'file-audio',
            '电影.mp4': 'file-video', '文章.htm': 'globe', '书.epub': 'book-open',
            '图纸.excalidraw.md': 'pen-tool', '示意.excalidraw': 'pen-tool',
            '脚本.py': 'file-code-2', '日志.jsonl': 'file-json', '归档.tar.gz': 'file-archive',
            '条目.csv': 'file-spreadsheet', '演讲.pptx': 'presentation', '文字.txt': 'notebook-text',
            '草稿.pdf.bak': 'file', 'LICENSE': 'file',
        }
        self.render(''.join(f'<div class="nav-file-title" data-path="A.md/{name}">'
                            f'<div class="nav-file-title-content" id="f{i}">{name}</div></div>'
                            for i, name in enumerate(files)))
        for i, (name, icon) in enumerate(files.items()):
            with self.subTest(name=name):
                self.assertEqual(self.icon(f'#f{i}', '::before'), 'lucide-' + icon)
                self.assertEqual(self.style(f'#f{i}', 'pointer-events', '::before'), 'none')

    def test_list_depth_and_grouping_in_both_views(self):
        self.render('''<style>
            .list-bullet::after {content:''; border-radius:50%; background-color:gray}
            .markdown-rendered .task-list-item > .list-bullet {display:none}
            </style><div class="markdown-rendered"><ul><li id="r1"><span class="list-bullet"></span>Root
            <ul><li id="r2"><span class="list-bullet"></span>索引
            <ul><li id="r3"><span class="list-bullet"></span>文档解析</li></ul></li></ul></li>
            <li class="task-list-item"><span class="list-bullet"></span><input type="checkbox"></li></ul></div>
            <div class="markdown-source-view mod-cm6 is-live-preview">''' + ''.join(
            f'<div id="e{i}" class="cm-line HyperMD-list-line HyperMD-list-line-{i}">'
            + ('<div class="cm-fold-indicator"></div>' if i < 3 else '') +
            f'<span class="cm-formatting-list"><span class="list-bullet"></span></span><span class="cm-list-{i}">Item</span></div>'
            for i in (1, 2, 3)) + '</div>')
        for view, path in [('r', ' > .list-bullet'), ('e', ' .list-bullet')]:
            with self.subTest(view=view):
                shapes = [(self.style(f'#{view}{i}' + path, 'border-radius', '::after'),
                           self.style(f'#{view}{i}' + path, 'background-color', '::after')) for i in (1, 2, 3)]
                self.assertEqual(len(set(shapes)), 3)
                self.assertGreater(float(self.style(f'#{view}2', 'padding-top')[:-2]), 0)
                self.assertEqual(float(self.style(f'#{view}3', 'padding-top')[:-2]), 0)
        self.assertEqual(self.style('.task-list-item .list-bullet', 'display'), 'none')

    def test_live_preview_aligns_bullet_and_task_text_without_changing_source(self):
        self.render('''<style>
            .cm-formatting-list-ul {display:inline-block; width:22px}
            .task-list-label {display:inline-block; width:30px}
            </style><div class="markdown-source-view mod-cm6 is-live-preview">
            <div class="HyperMD-list-line"><span class="cm-formatting-list-ul"></span><span id="item">AI</span></div>
            <div class="HyperMD-task-line"><label class="task-list-label"></label><span id="task">RAG</span></div></div>''')
        offset = self.page.evaluate('''Math.abs(document.querySelector('#item').getBoundingClientRect().left -
            document.querySelector('#task').getBoundingClientRect().left)''')
        self.assertLessEqual(offset, 1)
        self.page.locator('.markdown-source-view').evaluate("el=>el.classList.remove('is-live-preview')")
        self.assertEqual(self.style('.cm-formatting-list-ul', 'padding-inline-end'), '0px')

    def test_task_meanings_in_both_views(self):
        for mark, icon in {'/': 'circle-dot', '!': 'triangle-alert', '>': 'circle-arrow-right',
                           '*': 'star', '?': 'circle-help', '-': 'circle-minus', 'x': 'check'}.items():
            with self.subTest(mark=mark):
                checkbox = '<input class="task-list-item-checkbox" checked type="checkbox">'
                self.render(f'''<ul class="markdown-rendered"><li class="task-list-item is-checked" data-task="{mark}">{checkbox}
                    <ul><li class="task-list-item" data-task=""><input type="checkbox" class="task-list-item-checkbox" id="child"></li></ul>
                    </li></ul><div class="markdown-source-view mod-cm6"><div class="HyperMD-task-line" data-task="{mark}">
                    <label class="task-list-label">{checkbox}</label></div></div>''')
                for selector in ['li > :checked', 'label > :checked']:
                    self.assertEqual(self.icon(selector, '::after'), 'lucide-' + icon)
                self.assertEqual(self.style('#child', 'mask-image', '::after'), 'none')

    def test_nested_unknown_task_keeps_host_marker(self):
        self.render('''<style>input:checked::after { mask-image: linear-gradient(red, blue) }</style>
            <li class="task-list-item" data-task="/"><ul><li class="task-list-item" data-task="z">
            <input type="checkbox" checked class="task-list-item-checkbox"></li></ul></li>''')
        self.assertIn('linear-gradient', self.style('input', 'mask-image', '::after'))

    def test_offline_distribution(self):
        self.assertIn('Lucide Contributors', CSS)
        self.assertNotRegex(CSS, r'''@import|url\(["']?(?!data:)[a-z]+://''')

    def contrast(self, fg, bg):
        colors = self.page.evaluate('''colors => colors.map(color => {
            const ctx = document.createElement('canvas').getContext('2d');
            ctx.fillStyle = color;
            ctx.fillRect(0, 0, 1, 1);
            return [...ctx.getImageData(0, 0, 1, 1).data].slice(0, 3);
        })''', [fg, bg])
        a, b = sorted(map(luminance, colors))
        return (b + .05) / (a + .05)

    def test_text_and_focus_contrast(self):
        for mode in ['light', 'dark']:
            for accent in [None, '#fff', '#000', '#ff0']:
                with self.subTest(mode=mode, accent=accent):
                    self.render('''<main style="background:var(--background-primary)">
                        <input type="text"></main>''', mode)
                    if accent:
                        self.page.locator('body').evaluate("(el,c)=>el.style.setProperty('--lavenderline-accent',c)", accent)
                    self.page.locator('input').focus()
                    bg = self.style('main', 'background-color')
                    self.assertGreaterEqual(self.contrast(self.style('input', 'border-top-color'), bg), 3)
                    for name in ['normal', 'muted', 'accent']:
                        self.page.locator('main').evaluate(f"el => el.style.color='var(--text-{name})'")
                        self.assertGreaterEqual(self.contrast(self.style('main', 'color'), bg), 4.5, name)

    def test_cancelled_parent_does_not_strike_through_children(self):
        self.render('''<ul><li class="task-list-item" data-task="-">Cancelled
            <ul><li class="task-list-item" data-task="">Still open</li></ul></li></ul>''')
        self.assertEqual(self.style('li:has(ul)', 'text-decoration-line'), 'none')
        self.assertEqual(self.style('li li', 'color'), self.style('body', 'color'))

    def test_narrow_status_bar_reserves_space(self):
        self.render('''<style>body { margin:0 } .status-bar { position:fixed; bottom:0 }</style>
            <main class="app-container" style="display:flex; flex-direction:column; height:100vh">
            <section style="flex:1"></section><footer class="status-bar">Word count</footer></main>''')
        self.assertTrue(self.page.evaluate('''document.querySelector('section').getBoundingClientRect().bottom
            <= document.querySelector('footer').getBoundingClientRect().top'''))

    def test_warning_has_distinct_edge_even_without_icon(self):
        self.render('<aside class="callout" data-callout="warning"></aside><div class="callout"></div>')
        self.assertNotEqual(self.style('aside', 'border-left-color'), self.style('div', 'border-left-color'))

    def test_callouts_accept_legacy_and_current_host_colors(self):
        for color in ('0, 191, 188', '#00bfbc'):
            self.render(f'<aside class="callout" style="--callout-color:{color}"></aside>')
            self.assertEqual(self.style('aside', 'border-top-width'), '1px')

    def test_editor_code_background_covers_long_line(self):
        self.render('''<style>.markdown-source-view.mod-cm6.is-readable-line-width .cm-line {max-width: 720px}</style>
            <div class="markdown-source-view mod-cm6 is-readable-line-width"><div class="cm-scroller">
            <div class="cm-line HyperMD-codeblock">''' + 'word ' * 150 + '</div></div></div>')
        self.assertTrue(self.page.locator('.cm-line').evaluate('el => el.clientWidth >= el.scrollWidth'))
        self.assertTrue(self.page.locator('.cm-scroller').evaluate('el => el.scrollWidth > el.clientWidth'))

    def test_long_code_scrolls_inside_reading_view(self):
        self.render('<div class="markdown-rendered"><pre><code>' + 'word ' * 150 + '</code></pre></div>')
        self.assertTrue(self.page.locator('pre').evaluate('el => {el.scrollLeft = 50; return el.scrollLeft > 0 && document.body.scrollWidth <= innerWidth}'))

    def test_style_settings_reach_controls(self):
        self.render('''<style>.markdown-preview-view { font-size: 16px }</style>
            <div class="markdown-reading-view"><div class="markdown-preview-view"></div></div>
            <input type="text">''', 'dark')
        self.page.locator('body').evaluate('''el => el.style.cssText =
            '--lavenderline-accent:#ff0000; --lavenderline-radius:9px; --lavenderline-font-size:17px' ''')
        self.assertEqual(self.style('.markdown-preview-view', 'font-size'), '17px')
        self.assertEqual(self.style('input', 'border-radius'), '9px')
        self.page.locator('input').focus()
        red_focus = self.style('input', 'border-top-color')
        self.page.locator('body').evaluate("el=>el.style.setProperty('--lavenderline-accent','#0000ff')")
        self.assertNotEqual(self.style('input', 'border-top-color'), red_focus)
