# 生成 ../zh-cn-menus.css（Tern 0.9.38 实测结构）
#
# 菜单项只有 class="mi" / "mi-row" 和直接文本，没有 data-* 可区分；同一个
# .pop.ctx 容器服务窗格菜单、标签页菜单、文件菜单、PiP 菜单。定位只用结构特征：
#   · 标签页菜单：唯一带色板（.tn-tc-sws）的菜单
#   · 窗格菜单：至少 13 个 button.mi，且不含色板；尾部 11 个固定条目用
#     :nth-last-child 从末尾锚定（顶部「复制 / 复制会话链接」会整体移位，末尾不会）
#   · 顶部 2 / 3 / 4 条前面的那组，用「第一条分隔线是第几个子节点」区分
# 注入方式：font-size:0 隐藏直接文本（应用侧对 .mi 有 !important 字号，必须跟着加），
#   ::after 写中文，用 flex order 把文字排在图标之后、按键芯片之前（芯片 .sub 排到 order 3）。
import io, os

HEAD = '''/* ══ 菜单汉化（Tern 0.9.38 实测）═══════════════════════════════════
 * 菜单项只有 class="mi" / "mi-row" 和直接文本，没有任何 data-* 可区分；
 * 同一个 .pop.ctx 容器服务窗格菜单、标签页菜单、文件菜单、PiP 菜单。
 * 因此只用「结构特征」定位，不按纯位置硬套：
 *   · 标签页菜单：唯一带色板（.tn-tc-sws）的菜单
 *   · 窗格菜单：≥13 个 button.mi 且无色板；尾部条目用 :nth-last-child 锚定
 *     （有选区时顶部多出「复制」，「复制会话链接」也可能缺席，位置随之前后移动）
 * 注入方式：font-size:0 隐藏直接文本（应用侧对 .mi 有 !important 字号，必须跟着加），
 *   ::after 写中文，用 flex order 把文字排在图标之后、按键芯片之前。
 * 芯片在 0.9.38 里是 span.kbds.plain 的纯文本（不再有 .kbd 子节点），所以
 *   老版本按 `.kbds > .kbd:nth-of-type(4)` 判定的签名失效——这就是 0.7.0 的菜单规则在 0.9.38 全线不动的原因。
 */

/* ── 账户菜单（点左上角头像）──────────────────────────────────── */
'''

ACCOUNT = [
    ".tn-hp .tn-hp-me > .tn-hp-acts > .tn-hp-act > .lbl { font-size: 0; }",
    ".tn-hp .tn-hp-me > .tn-hp-acts > .tn-hp-act > .lbl::after { font-size: 13px; font-weight: inherit; color: inherit; letter-spacing: 0; }",
    '.tn-hp .tn-hp-me > .tn-hp-acts > .tn-hp-act:nth-of-type(1) > .lbl::after { content: "前往 Stencil"; }',
    '.tn-hp .tn-hp-me > .tn-hp-acts > .tn-hp-act:nth-of-type(2) > .lbl::after { content: "设置…"; }',
    '.tn-hp .tn-hp-me > .tn-hp-acts > .tn-hp-act:nth-of-type(3) > .lbl::after { content: "退出登录"; }',
    ".tn-hp > .tn-hp-acts > .tn-hp-act > .lbl { font-size: 0; }",
    '.tn-hp > .tn-hp-acts > .tn-hp-act > .lbl::after { content: "切换主机…"; font-size: 13px; font-weight: inherit; color: inherit; letter-spacing: 0; }',
]

# 标签页右键菜单：条目 1..6 为 button.mi，色板 / 滑块行单独处理
TAB_SCOPE = ".pop.ctx:has(.tn-tc-sws)"
TAB_ITEMS = [
    (1, "重命名标签页…"),
    (2, "整理标签页标题"),
    (3, "新建标签页"),
    (4, "把标签页移到窗口…"),
    (5, "锁定会话"),
    (6, "关闭标签页"),
]

# 窗格右键菜单：从末尾锚定，实测三种形态（18 / 17 / 17 个子节点）末尾顺序一致
# ... 重启 Shell、分隔线、关闭块
PANE_TAIL = [
    (1, "关闭块"),
    (3, "重启 Shell"),
    (4, "录制窗格"),
    (5, "清屏并清除回滚"),
    (6, "在编辑器里打开回滚缓冲"),
    (7, "在回滚缓冲里查找"),
    (9, "停放窗格"),
    (10, "把窗格移到窗口…"),
    (11, "把窗格移到标签页…"),
    (12, "向下分屏"),
    (13, "向右分屏"),
]

PANE_SCOPE = ".pop.ctx:not(:has(.tn-tc-sws)):has(> button.mi:nth-last-child(13))"

# 顶部一组：形态由「第一条分隔线是第几个子节点」判定，条目序号用 nth-of-type
# 从 1 数（分隔线是 div、菜单项是 button，两者不同类，互不干扰）。
# 4 条：复制、粘贴、全选、复制会话链接（有选区）
# 3 条：粘贴、全选、复制会话链接
# 2 条：粘贴、全选（终端面板无选区）
PANE_HEAD = [
    ("> div.sep:nth-child(5)", ["复制", "粘贴", "全选", "复制会话链接"]),
    ("> div.sep:nth-child(4)", ["粘贴", "全选", "复制会话链接"]),
    ("> div.sep:nth-child(3)", ["粘贴", "全选"]),
]

# 【已废弃，勿启用】按快捷键芯片文字匹配：CSS 无法选择「文本等于某值」，
# 项序又会随选区与「复制会话链接」有无而移动，所以首组定位一律以第一条
# 分隔线为锚，前缀项不参与首组编号。
# KEYED_HEAD = [
#     ("ctrl+shift+c", "复制"),
#     ("ctrl+shift+v", "粘贴"),
#     ("ctrl+alt+shift+a", "全选"),
# ]


def gen():
    out = [HEAD]
    out.append("\n".join(ACCOUNT) + "\n")

    out.append("\n/* ── 标签页右键菜单 ──────────────────────────────────────────── */\n")
    out.append(".pop.ctx:has(.tn-tc-sws) > button.mi { font-size: 0 !important; }\n")
    out.append(".pop.ctx:has(.tn-tc-sws) > button.mi::after { font-size: 13px !important; font-weight: inherit; color: inherit; letter-spacing: 0; order: 1; }\n")
    out.append(".pop.ctx:has(.tn-tc-sws) > button.mi > .sub { order: 3; }\n")
    out.append("\n".join('%s > button.mi:nth-of-type(%d)::after { content: "%s"; }' % (TAB_SCOPE, n, t) for n, t in TAB_ITEMS) + "\n")
    out.append(".pop.ctx:has(.tn-tc-sws) > .mi-row { font-size: 0 !important; }\n")
    out.append(".pop.ctx:has(.tn-tc-sws) > .mi-row::after { font-size: 13px !important; font-weight: inherit; color: inherit; letter-spacing: 0; order: -1; }\n")
    out.append('.pop.ctx:has(.tn-tc-sws) > .mi-row:has(.tn-tc-sws)::after { content: "颜色"; }\n')
    out.append('.pop.ctx:has(.tn-tc-sws) > .sep + .mi-row:has(.sld)::after { content: "虚拟 CPU"; }\n')
    out.append('.pop.ctx:has(.tn-tc-sws) > .mi-row:has(.sld) + .mi-row:has(.sld)::after { content: "内存"; }\n')

    out.append("\n/* ── 窗格右键菜单（终端 / 文件 / PiP 面板）────────────────────── */\n")
    out.append("%s { min-width: 300px; }\n" % PANE_SCOPE)
    out.append("%s > button.mi { font-size: 0 !important; }\n" % PANE_SCOPE)
    out.append("%s > button.mi::after { font-size: 13px !important; font-weight: inherit; color: inherit; letter-spacing: 0; order: 1; }\n" % PANE_SCOPE)
    out.append("%s > button.mi > .sub { order: 3; }\n" % PANE_SCOPE)
    out.append("\n".join('%s > button.mi:nth-last-child(%d)::after { content: "%s"; }' % (PANE_SCOPE, n, t) for n, t in PANE_TAIL) + "\n")

    # 首组一律用「:nth-of-type」而不是「:nth-child」：分隔线是 div，菜单项是
    # button，nth-of-type 只数同类兄弟，序号天然从分隔线后的第一项起算为 1，
    # 不会被分隔线自身或前缀条目（复制会话链接）带偏。
    # 4 条：复制、粘贴、全选、复制会话链接（有选区）
    # 3 条：粘贴、全选、复制会话链接
    # 2 条：粘贴、全选（终端面板无选区）
    out.append("\n/* 顶部一组：按第一条分隔线的位置定形态，条目序号用 nth-of-type 从 1 数 */\n")
    for i, (cond, labels) in enumerate(PANE_HEAD):
        for n, t in enumerate(labels, start=1):
            out.append('%s:has(%s) > button.mi:nth-of-type(%d)::after { content: "%s"; }\n'
                       % (PANE_SCOPE, cond, n, t))
    return "".join(out)


css = gen()
_out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "zh-cn-menus.css")
io.open(_out, "w", encoding="utf-8").write(css)
print("rules:", css.count("{"), "bytes:", len(css.encode("utf-8")))
