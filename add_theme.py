#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""给站内所有 HTML 注入配色切换所需的两行脚本。可重复运行，不会重复插入。

用法（在站点根目录执行）：
    python3 add_theme.py
"""
import os
import sys

INLINE = (
    '<script>document.documentElement.setAttribute("data-theme",'
    '(function(){try{var p=localStorage.getItem("longe-theme")||"auto";'
    'if(p==="light"||p==="dark")return p;'
    'return (window.matchMedia&&window.matchMedia("(prefers-color-scheme: dark)").matches)?"dark":"light";}'
    'catch(e){return "light"}})());</script>'
)


def main(root='.'):
    changed = 0
    for dirpath, dirnames, files in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in ('.git', '__MACOSX', 'node_modules')]
        for name in files:
            if not name.lower().endswith('.html'):
                continue
            path = os.path.join(dirpath, name)
            rel = os.path.relpath(path, root)
            depth = rel.count(os.sep)
            prefix = '../' * depth

            with open(path, 'r', encoding='utf-8', errors='ignore') as f:
                html = f.read()

            if 'longe-theme' in html and 'js/theme.js' in html:
                continue

            head_at = html.find('<head')
            if head_at == -1:
                print('skip (no <head>):', rel)
                continue
            head_end = html.find('>', head_at)
            if head_end == -1:
                print('skip (bad head):', rel)
                continue

            if 'longe-theme' not in html:
                html = html[:head_end + 1] + '\n    ' + INLINE + html[head_end + 1:]

            if 'js/theme.js' not in html:
                tag = '<script src="%sjs/theme.js" defer></script>\n' % prefix
                idx = html.rfind('</head>')
                if idx == -1:
                    print('skip (no </head>):', rel)
                    continue
                html = html[:idx] + tag + html[idx:]

            with open(path, 'w', encoding='utf-8') as f:
                f.write(html)
            changed += 1

    print('updated %d files' % changed)


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else '.')