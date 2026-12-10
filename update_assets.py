#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""给 css/notes.css 和 js/theme.js 的引用加上版本号，强制浏览器重新下载。

每次改完样式运行一次（版本号默认用当天日期 + 时分，自动变化）：

    python3 update_assets.py

效果：<link href="css/notes.css"> -> <link href="css/notes.css?v=202612101958">
"""
import os
import re
import sys
import time

VERSION = time.strftime('%Y%m%d%H%M')
ASSETS = ['notes.css', 'theme.js']


def main(root='.', version=None):
    ver = version or VERSION
    changed = 0
    for dirpath, dirnames, files in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in ('.git', '__MACOSX', 'node_modules')]
        for name in files:
            if not name.lower().endswith('.html'):
                continue
            path = os.path.join(dirpath, name)
            with open(path, 'r', encoding='utf-8', errors='ignore') as f:
                html = f.read()
            new = html
            for asset in ASSETS:
                pat = re.compile(r'(["\'])([^"\']*?' + re.escape(asset) + r')(\?v=[^"\']*)?\1')
                new = pat.sub(lambda m: '%s%s?v=%s%s' % (m.group(1), m.group(2), ver, m.group(1)), new)
            if new != html:
                with open(path, 'w', encoding='utf-8') as f:
                    f.write(new)
                changed += 1
    print('updated %d files, version=%s' % (changed, ver))


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else '.',
         sys.argv[2] if len(sys.argv) > 2 else None)