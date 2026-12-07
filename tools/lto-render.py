#!/usr/bin/env python3
# Render a Licence to Operate (licence.json) as an image, built only from the licence's own fields.
# usage: python3 tools/lto-render.py <licence.json> <out.svg> [--png out.png] [--link <url of licence.json at its commit>]
# SVG needs nothing but Python. --png uses the container's Chromium through Playwright (node), when present.
# Shared tool: any cl-*.licence-to-operate twin may maintain it (Dinis Cruz, 7 Dec 2026 ~14:54 UTC).
import json, sys, html, hashlib, subprocess, os, textwrap
a = sys.argv[1:]
src, out = a[0], a[1]
png = a[a.index('--png') + 1] if '--png' in a else None
link = a[a.index('--link') + 1] if '--link' in a else ''
raw = open(src, 'rb').read(); L = json.loads(raw)
e = lambda s: html.escape(str(s))
state = str(L.get('state', '?')); ok = state == 'issued'
colour = {'issued': '#1a7f37', 'expired': '#6e7781', 'revoked': '#cf222e', 'suspended': '#bf8700'}.get(state, '#6e7781')
W = 900; y = 0; parts = []
def text(x, yy, s, size=16, weight='normal', fill='#1f2328', anchor='start'):
    parts.append(f'<text x="{x}" y="{yy}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}">{e(s)}</text>')
# header band
parts.append(f'<rect x="0" y="0" width="{W}" height="96" fill="{colour}"/>')
text(32, 42, 'LICENCE TO OPERATE', 26, 'bold', '#ffffff')
text(32, 74, f"{L.get('account', '')}", 16, 'normal', '#ffffff')
text(W - 32, 42, state.upper(), 26, 'bold', '#ffffff', 'end')
text(W - 32, 74, str(L.get('result', '')), 16, 'normal', '#ffffff', 'end')
y = 140
text(32, y, L.get('agent', '?'), 30, 'bold'); y += 34
text(32, y, f"generation {L.get('generation', '?')}  ·  {L.get('session', '')}", 15, 'normal', '#57606a'); y += 40
rows = [('Parent', L.get('parent', '')), ('Issued by', L.get('issued_by', '')), ('Issued at', L.get('issued_at', '')), ('Valid until', L.get('valid_until', ''))]
for k, v in rows:
    text(32, y, k, 14, 'bold', '#57606a')
    for i, line in enumerate(textwrap.wrap(str(v), 88) or ['']):
        text(170, y + i * 20, line, 14);
    y += 20 * max(1, len(textwrap.wrap(str(v), 88))) + 8
# the four reviews as tiles
y += 12; text(32, y, 'Reviews', 14, 'bold', '#57606a'); y += 14
rv = L.get('reviews', {}); tw = (W - 64 - 3 * 16) / 4
for i, r in enumerate(['jml', 'abp', 'security', 'accountant']):
    v = str(rv.get(r, 'missing')); p = '(pass)' in v
    x = 32 + i * (tw + 16)
    parts.append(f'<rect x="{x}" y="{y}" width="{tw}" height="70" rx="8" fill="{"#dafbe1" if p else "#ffebe9"}" stroke="{"#1a7f37" if p else "#cf222e"}"/>')
    text(x + tw / 2, y + 28, r.upper(), 16, 'bold', '#1f2328', 'middle')
    text(x + tw / 2, y + 52, v, 13, 'normal', '#57606a', 'middle')
y += 100
text(32, y, 'Conditions', 14, 'bold', '#57606a'); y += 22
for c in L.get('conditions', []):
    for i, line in enumerate(textwrap.wrap('• ' + str(c), 110)):
        text(40 if i else 32, y, line, 13); y += 18
    y += 4
y += 16
sha = hashlib.sha256(raw).hexdigest()
text(32, y, f'licence.json sha256 {sha[:32]}…', 12, 'normal', '#57606a'); y += 18
if link:
    for line in textwrap.wrap(link, 120): text(32, y, line, 12, 'normal', '#0969da'); y += 16
text(32, y + 4, 'Rendered from licence.json by tools/lto-render.py; the licence file and the ledger are the record, not this image.', 12, 'normal', '#57606a'); y += 30
svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{y}" viewBox="0 0 {W} {y}" font-family="Helvetica, Arial, sans-serif">'
       f'<rect width="{W}" height="{y}" fill="#ffffff" stroke="{colour}" stroke-width="4"/>' + ''.join(parts) + '</svg>\n')
open(out, 'w').write(svg); print('svg', out)
if png:
    js = ("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({deviceScaleFactor:2});"
          f"await p.goto('file://{os.path.abspath(out)}');const s=await p.$('svg');await s.screenshot({{path:'{os.path.abspath(png)}'}});await b.close();}})();")
    r = subprocess.run(['node', '-e', js], capture_output=True, text=True)
    print('png', png) if r.returncode == 0 else print('png failed (SVG still written):', r.stderr[-300:])
