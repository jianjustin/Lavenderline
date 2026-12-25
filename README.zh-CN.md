# Lavenderline

[English](README.md) · 简体中文

Lavenderline 是一款 Obsidian 主题，采用中性表面、薰衣草色点缀和紧凑的文件列表，设计参考 [shadcn/ui](https://ui.shadcn.com/) 与 [Things 主题](https://github.com/colineckert/obsidian-things)。

## 特性

- **深浅双配色**：链接、激活项和键盘焦点统一使用薰衣草色高亮。
- **桌面端紧凑导航**：激活标签页有底色区分，文件夹和文件类型带 Lucide 图标，窄窗口下状态栏可横向滚动。
- **阅读视图与实时预览**统一排版标题、标签、表格和标注（Callout）。嵌套列表符号随层级改变形状，长代码行可在代码块内横向滚动。
- **八种任务状态**：自定义标记有各自的图标，嵌套任务的样式互不影响。
- **可选自定义**：通过 Style Settings 插件调整主题色、圆角和正文字号。
- **完全离线**：图标内嵌，字体使用系统字体。

## 安装

主题要求 Obsidian 1.5.0 或更高版本。

1. 从 [GitHub Releases](https://github.com/jianjustin/Lavenderline/releases/latest) 下载 `theme.css` 和 `manifest.json`。
2. 在库目录创建 `<vault>/.obsidian/themes/Lavenderline/`，把两个文件直接放进该文件夹。
3. 在 Obsidian 中打开 **设置 → 外观 → 主题**，选择 **Lavenderline**。

升级时用新版本的文件替换这两个文件即可；想切回原主题，在同一个设置菜单里选回之前的主题。

## 自定义

打开 **设置 → Style Settings → Lavenderline**，可以调整主题色（默认 `#8b7cf6`）、圆角（默认 `6px`）和正文字号（默认 `15px`）。这些控件由可选的 [Style Settings 插件](https://github.com/mgmeyers/obsidian-style-settings)提供。

开启 **设置 → 编辑器 → 可读行宽** 后，正文最大宽度为 `720px`。长代码行在阅读视图的代码块内和实时预览的编辑器中均可横向滚动。

## 文件图标与列表

文件夹展开和折叠时显示不同的 Lucide 图标。文件图标按文件名后缀区分，支持 `.excalidraw.md` 这类复合后缀。主题为笔记、Canvas、Bases、绘图、PDF、图片、音频、视频、网页、电子书、文档、表格、演示文稿、压缩包、代码和数据分别配了图标，无法识别的文件显示通用文件图标。文件列表中显示哪些文件由 Obsidian 决定。

在阅读视图和实时预览中，嵌套列表符号从实心圆点过渡到圆环，再到小方块；父级条目与子列表之间留出分组间距，列表内的长链接自动换行。纯源码模式保留原始 Markdown 标记。

## 任务图标

在 Markdown 中输入标记即可显示对应的任务状态。这些只是视觉样式，复选框点击和完成计数由 Obsidian 及其他插件决定。

| Markdown | 含义 |
| --- | --- |
| `- [ ]` | 待办 |
| `- [x]` 或 `- [X]` | 完成 |
| `- [/]` | 进行中 |
| `- [!]` | 重要 |
| `- [>]` | 已推迟 |
| `- [?]` | 有疑问 |
| `- [*]` | 已收藏 |
| `- [-]` | 已取消 |

其他标记保持 Obsidian 的默认外观。自定义状态在阅读视图和实时预览中渲染复选框时可见。

## 图标与开发

工具栏使用 Obsidian 内置的 Lucide 图标。文件、文件夹和任务掩码是来自 [lucide-static 0.468.0](https://www.npmjs.com/package/lucide-static/v/0.468.0) 的 URL 编码 SVG，保留原始几何形状，ISC 和 MIT 许可声明附在 `theme.css` 内。主题无构建步骤，也没有运行时依赖。

运行渲染测试需要 Python 3.10+ 和虚拟环境。

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install playwright
python -m playwright install chromium
python -m unittest discover -s tests
```

想使用已安装的 Google Chrome 而不下载 Chromium，可跳过浏览器安装步骤，运行 `CHROME_CHANNEL=chrome python -m unittest discover -s tests`。测试覆盖代表性标记；改动宿主选择器时，请在 Obsidian 中同时检查两种视图模式。
