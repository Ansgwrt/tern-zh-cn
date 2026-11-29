# tern-zh-cn · Tern 简体中文汉化

[Tern](https://stencil.so/tern)（Stencil 的 Rust 原生终端）的简体中文插件。Tern 目前没有 i18n 框架，本插件用官方插件机制做「半汉化」：

- **命令面板全中文**：把 0.9.29 的 **240 条内置动作**注册成中文包装命令（`cx.actions:list()` 导出，25 个中文分组）。`Ctrl+Shift+P` 直接打中文搜索执行，如「新建标签页」「向右拆分」「更换主题」「检查更新」。
- **界面静态文字**：命令面板页签与底部提示、设置面板导航与正文（14 页标题、97 个节标题、12 页整页文案）、文件面板空目录、顶栏标签页右键菜单、终端/聊天/PiP 窗格右键菜单（三种形态全覆盖）、设置页搜索框占位符、顶栏与窗口按钮的悬停提示（tooltip）。

适用版本：**Tern 0.9.29 / 0.9.38**（Windows x64 实测）。插件版本 **0.7.4**。

![设置面板中文导航](docs/localization-prefs-appearance.png)

![命令面板中文命令](docs/localization-palette.png)

![键盘页中文条目](docs/localization-prefs-keyboard.png)

![顶栏右键菜单中文](docs/localization-menu-tab.png)

---

## 安装

### 方式一：从 GitHub 装（推荐）

```sh
tern plugin install github.com/Ansgwrt/tern-zh-cn
```

也可以在 Tern 里：`Preferences（Ctrl+,）› Plugins › 填 github 地址 › Install`。

装完执行一次让样式生效：

```sh
tern plugin reload zh-cn
```

窗口样式表在窗口启动时载入；若界面没变，**关掉 Tern 重开一次**（会话由守护进程保留，不会丢）。

### 方式二：本地目录装

```sh
git clone https://github.com/Ansgwrt/tern-zh-cn.git
tern plugin link ./tern-zh-cn        # 就地使用，改文件后 reload 即可
# 或
tern plugin install ./tern-zh-cn --force
```

插件实际安装目录（Windows）：`%APPDATA%\Tern\plugins\zh-cn`。

---

## 验证安装

```sh
tern plugin list                     # 应显示  zh-cn 0.7.4 中文汉化 — window ready
tern ctl css                         # 应含 plugin:local:zh-cn:styles（三份样式表合并加载）
tern ctl palette                     # 命令面板，中文行 240 条
```

界面里检查三处：

1. `Ctrl+Shift+P` → 输入「新建」→ 出现中文命令；
2. `Ctrl+,` → 左侧导航是「应用 / 系统」+ 中文项，正文中文；
3. 右键顶栏标签页 → 「重命名标签页…」「关闭标签页」等；右键任意窗格 → 「向右分屏」「关闭块」等。

---

## 更新

```sh
tern plugin install github.com/Ansgwrt/tern-zh-cn --force   # 覆盖安装最新版
tern plugin reload zh-cn
```

自己改了文件想立刻看效果：

```sh
tern plugin reload zh-cn      # 重载插件
# 样式改动需要窗口重新载入：关掉 Tern 重开
```

## 更新记录

| 版本 | 内容 |
|---|---|
| 0.7.4 | 修复窗格右键菜单首组（复制 / 粘贴 / 全选 / 复制会话链接）整体串位：首组序号改用 `button.mi:nth-of-type(n)`，`nth-child` 会把分隔线算进去 |
| 0.7.3 | 顶栏 / 窗口 / 窗格头 19 个按钮的悬停提示汉化（`body:has(TRIGGER:hover)` 白名单） |
| 0.7.2 | 窗格（终端 / 聊天 / PiP）右键菜单三种形态全汉化；设置页搜索框占位符 |
| 0.7.1 | 适配 Tern 0.9.38：补全设置页正文、主题格子提示、数据库/会话/主机页 |
| 0.7.0 | 标签页右键菜单、账户菜单、文件面板空目录 |

## 卸载

```sh
tern plugin remove zh-cn
```

界面恢复英文；不会改动 Tern 自身文件。

---

## 覆盖范围

| 区域 | 状态 |
|---|---|
| 命令面板：页签、底部提示、空状态、240 条中文命令 | ✅ |
| 设置：标题、分组、14 个导航项 | ✅ |
| 设置正文：14 页标题 + 97 个节标题 | ✅ |
| 设置正文整页：通用、智能体、外观、终端、会话、主机、高级、笔记本、Carly、插件、数据库、Git、键盘 | ✅ |
| 文件面板空目录 | ✅ |
| 顶栏标签页右键菜单：8 项 | ✅ |
| 窗格（终端/聊天/PiP）右键菜单：18 项 / 17 项两种首组、共 3 种形态 | ✅ |
| 设置页搜索框占位符（「搜索设置」）| ✅ |
| 顶栏 / 窗口 / 窗格头 19 个按钮的悬停提示（tooltip）| ✅ |
| 透镜页正文 | ⏳ 待做 |
| 文件树右键菜单（`div.pop`，17 项随选中对象变化）| ⛔ 条目集合不稳定，硬套位置会错标 |
| 其余控件的 tooltip | ⛔ 需逐个列入 `TRIGGERS`，未收录的保持英文原样 |
| 命令面板 / 查找栏占位符（`Run a command or go to a pane…`、`Find in scrollback`）| ⛔ 打开即聚焦，覆盖层会被立刻隐藏；`::placeholder{content}` 不渲染 |
| toast / 错误 / 对话框 | ⛔ 运行时字符串，无文本钩子 |

逐项依据与实测 DOM 见 [LOCALIZATION.md](LOCALIZATION.md)。

---

## 已知限制

- **Tern 升级会失配**：选择器按 0.9.29 实测 DOM 写成，Tern 改版后部分文字可能「复活」，需要照 `LOCALIZATION.md` 的 DOM 表更新。
- **键盘页较重**：该页有 1.7 万元素，样式计算约 0.26s（不装插件 0.09s），切换整页约 0.8s。为了中文，这是纯 CSS 方案的代价。
- **样式体积上限**：插件 `styles` 合计不能超过 256 KiB，超了整份样式会被 Tern 拒载（报 `styles are larger than 256 KiB`）。当前三份合计约 237 KiB（`zh-cn.css` 224 KiB + `zh-cn-menus.css` 7 KiB + `zh-cn-tooltips.css` 6 KiB），再加页面前需要拆文件。
- **部分菜单项保持英文**：复制会话链接、把标签页移到窗口… —— 是否出现会改变按钮序号，硬套会错标。
- **tooltip 靠白名单**：只在悬停已知控件时改写气泡文字（`body:has(TRIGGER:hover)`），新按钮要手动补进 `tools/gen_tooltips_css.py` 的 `TRIGGERS`。

---

## 实现方式

- `window.luau`：`tern.command` 注册 240 条中文包装命令，`run` 里调用 `cx:action("<原 id>")`，不改行为；失败弹中文提示。
- `zh-cn.css`：`font-size: 0` 隐藏原文 + `::after { content: "中文" }` 注入。
  - 页面级翻译用「变量表」：14 条带 `:has()` 的规则按「被选中的导航项」判定当前页，正文规则用 `var()` 取值 —— 引擎在有 `:has()` 时会丧失规则索引，键盘页会从 0.26s 恶化到 2.3s。
  - 中文比拉丁字在字身框里更靠上，统一 `padding-top: 1px; margin-bottom: -1px` 做 1px 视觉对齐（伪元素上 `position/transform/vertical-align` 被引擎忽略）。
- `zh-cn-menus.css`：标签页菜单按结构特征（4 个按键芯片、色板、滑块、末两项）定位；窗格菜单用「尾部 `:nth-last-child` 锚定 11 项固定项 + 首组按第一条 `div.sep` 的位置区分 4/3/2 项」，`flex order` 把中文排到图标之后、芯片之前。
- 占位符覆盖层：`.pf-search` 上叠一个绝对定位的 `::after` 中文，配合 `> input::placeholder { color: transparent }` 隐掉英文；聚焦时清空 `::after`。

### 生成器（开发用）

```sh
python tools/gen_prefs_css.py     # 设置正文：填 BODY[(组, 序)] 表 → 生成 CSS
python tools/gen_menus_css.py     # 右键菜单规则
python tools/kb_build.py          # 键盘页：从动作表 + 手写表生成行文案
```

填完表跑一次，把生成的 `zh-cn.css` / `zh-cn-menus.css` 覆盖到插件目录，`tern plugin reload zh-cn` 并重开窗口即可。

---

## License

MIT
