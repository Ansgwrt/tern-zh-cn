#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""生成 zh-cn-tooltips.css —— 顶栏 / 窗格头 / 窗口按钮的原生 tooltip 汉化。

原理
----
Tern 的 tooltip 是一个单例节点：`div.tooltip > span.tt-lbl`（文字）+ `span.kbds > span.kbd`
（快捷键芯片，与 tt-lbl 同级）。文字由触发元素在悬停时写入，CSS 无法按触发者选择 tt-lbl。

绕法：用 `body:has(TRIGGER:hover)` 把「当前悬停的是谁」搬进选择器，于是可以逐触发器
改写 tt-lbl 的文字：`font-size: 0` 隐掉英文，`::before` 用 `!important` 补中文
（tt-lbl 自带声明优先级高于单条属性选择器，必须 !important）。快捷键芯片是 tt-lbl 的
兄弟节点，不受 font-size 影响，原样保留。

注意
----
- 只对表里列出的触发器生效，其余 tooltip 仍是英文原样（不会误伤）。
- `body:has()` 每帧只对 body 一个元素求值，成本远低于全树 `:has()`。
- `content` 是字面量，中文直接写死。

用法
----
    python tools/gen_tooltips_css.py --out ../zh-cn-tooltips.css
"""

import argparse
import io
import os

# (触发器选择器, 悬停时显示的中文)
# 选择器只用稳定的类名或 aria-label；aria-label 与英文 tooltip 标题一致。
TRIGGERS = [
    # ---- 顶栏左侧 ----
    ("#tabbar .tn-peers", "已登录 Stencil"),
    ("#tabbar .tn-session-tab", "切换会话"),
    # ---- 顶栏右侧按钮组 ----
    (".tb-add", "新建标签页"),
    (".tb-tools > .tn-files-t", "文件面板"),
    ('.tb-tools > [aria-label="Split right"]', "向右分屏"),
    ('.tb-tools > [aria-label="Split down"]', "向下分屏"),
    ('.tb-tools > [aria-label="Find"]', "查找"),
    (".tb-cmdk", "运行命令"),
    (".tb-prefs", "设置"),
    (".tn-ib-badge", "待处理通知"),
    # ---- 窗口按钮 ----
    (".csd-ctl > .csd-min", "最小化"),
    (".csd-ctl > .csd-max", "最大化"),
    (".csd-ctl > .csd-close", "关闭窗口"),
    # ---- 标签页 ----
    ("button.tt > .tn-tx", "关闭标签页"),
    # ---- 窗格头 ----
    (".tn-head .tn-zoomb", "放大块"),
    (".tn-head .tn-close", "关闭块"),
    (".tn-head .tn-pipb", "画中画"),
    (".tn-split", "分屏"),
    (".tn-pane > .tn-grip", "窗格菜单"),
]

HEADER = """/* Tern 简体中文 —— 原生 tooltip 汉化（由 tools/gen_tooltips_css.py 生成，勿手改）

   机制：tooltip 是单例 div.tooltip，文字写在 span.tt-lbl、快捷键芯片写在同级 span.kbds。
   CSS 无法「按触发者」选中 tt-lbl，所以用 body:has(TRIGGER:hover) 把触发者搬进选择器：
   悬停到已知控件时隐掉英文、补中文；芯片是兄弟节点，字号不受影响，原样保留。
   未列入的控件仍显示英文，不会被误伤。
*/

"""


def rule(trigger, zh):
    hover = "body:has(%s:hover)" % trigger
    out = []
    out.append("%s .tooltip > .tt-lbl { font-size: 0 !important; letter-spacing: 0 !important; }\n" % hover)
    out.append(
        '%s .tooltip > .tt-lbl::before { content: "%s" !important; font-size: 12px !important; '
        "letter-spacing: 0 !important; }\n" % (hover, zh)
    )
    return "".join(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="../zh-cn-tooltips.css")
    args = ap.parse_args()

    body = [HEADER]
    for trigger, zh in TRIGGERS:
        body.append("/* %s */\n" % zh)
        body.append(rule(trigger, zh))
        body.append("\n")

    css = "".join(body).rstrip() + "\n"
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), args.out)
    path = os.path.normpath(path)
    io.open(path, "w", encoding="utf-8", newline="\n").write(css)
    rules = css.count("\n") - css.count(":has(") * 0
    print("wrote %s  (%d triggers, %d bytes)" % (path, len(TRIGGERS), len(css.encode("utf-8"))))


if __name__ == "__main__":
    main()
