#!/usr/bin/env python3
"""Merge Themis Endocris into one self-contained HTML file.
Inlines css/style.css (with its fonts as data URLs), every js/data/*.js file and js/app.js,
so the page opens straight from disk with no other files.
Usage: python3 tools/build_single.py [out.html]
"""
import base64, os, re, sys
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(root, 'dist', 'Themis-Endocris.html')
rd = lambda p: open(os.path.join(root, p), encoding='utf-8').read()

html = rd('index.html')

# stylesheet, with font files turned into data URLs
css_tag = '<link rel="stylesheet" href="css/style.css">'
assert css_tag in html, 'index.html stylesheet tag changed'
css = rd('css/style.css')
def font(m):
    path = os.path.normpath(os.path.join(root, 'css', m.group(1)))
    return 'url(data:font/woff2;base64,' + base64.b64encode(open(path, 'rb').read()).decode() + ')'
css = re.sub(r'url\("(\.\./assets/fonts/[^"]+\.woff2)"\)', font, css)
html = html.replace(css_tag, '<style>\n' + css + '</style>')

# scripts, in page order
def script(m):
    js = rd(m.group(1)).replace('</script', '<\\/script')
    return '<script>\n' + js + '</script>'
html, n = re.subn(r'<script src="(js/[^"]+)"></script>', script, html)
assert n >= 2, 'no scripts found'

os.makedirs(os.path.dirname(out), exist_ok=True)
open(out, 'w', encoding='utf-8').write(html)
print(out, round(os.path.getsize(out) / 1e6, 2), 'MB,', n, 'scripts inlined')
