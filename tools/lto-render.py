#!/usr/bin/env python3
# Render a Licence to Operate (licence.json) as an image, built only from the licence's own fields.
# usage: python3 tools/lto-render.py <licence.json> <out.svg> [--png out.png] [--link <url of licence.json at its commit>] [--state <state from the ledger>]
#        python3 tools/lto-render.py <licence.json> --short [--link <url>] [--state <state>]   (text, for the after-compaction hook)
# Layout (v2, 8 Dec 2026): brief by cl-2.abp gen 3 (Site__Agent__ABP, design/2026-12-08__licence-image-brief.md) on Dinis Cruz's ~00:32 UTC ask
# in b.maestro gen 12's session ("we can make it so much better ... color code ... layout and the space"), with cl-2.security gen 5's
# usability rules: state as a word and a shape, never colour alone; every field escaped and truncated; no secrets, fingerprints only.
# 'denials' (ABP: what the agent can reach but must not use, by area; Dinis ~00:30 UTC 8 Dec) show as the 'Not allowed' block.
# SVG needs nothing but Python. --png uses the container's Chromium through Playwright (node), when present.
# Shared tool: any cl-*.licence-to-operate twin may maintain it (Dinis Cruz, 7 Dec 2026 ~14:54 UTC).
import json, sys, html, hashlib, subprocess, os, re, textwrap
a = sys.argv[1:]
src, out = a[0], (a[1] if len(a) > 1 else '--short')
png = a[a.index('--png') + 1] if '--png' in a else None
link = a[a.index('--link') + 1] if '--link' in a else ''
raw = open(src, 'rb').read(); L = json.loads(raw)
def t(s, n=120):
    s = re.sub(r'\s+', ' ', str(s if s is not None else '')).strip()
    return s if len(s) <= n else s[:n - 1] + '…'
e = lambda s: html.escape(str(s))
# Account C records carry no 'state' or 'account': state from --state (the ledger's word), else from 'result'; account from the agent prefix.
# L1 (cl-2.security gen 5, 33ef19f): the band shows only the ledger's word (--state); a licence's own 'state' is not trusted.
state = a[a.index('--state') + 1] if '--state' in a else 'unknown'
# L2: a machine-readable end in the past renders EXPIRED, whatever --state says.
import datetime
_now = datetime.datetime.now(datetime.timezone.utc)
for _v in [L.get('valid_until'), (L.get('validity') or {}).get('expires_at') if isinstance(L.get('validity'), dict) else None]:
    try:
        _d = datetime.datetime.fromisoformat(str(_v).replace('Z', '+00:00'))
        if _d.tzinfo is None: _d = _d.replace(tzinfo=datetime.timezone.utc)  # a missing Z is read as UTC, never as 'not expired'
        if _d < _now and state not in ('revoked', 'denied'): state = 'expired'  # REVOKED and DENIED win over EXPIRED
    except ValueError: pass
L.setdefault('account', str(L.get('agent', '')).split('.')[0])
# state word, shape, colours (fill, text-on-fill). Text contrast >= 4.5:1 on its fill; meaning also by word and shape.
ST = {'issued': ('LICENSED', 'tick', '#116329'), 'conditions': ('CONDITIONS', 'triangle', '#7d4e00'),
      'denied': ('DENIED', 'cross', '#a40e26'), 'expired': ('EXPIRED', 'clock', '#424a53'),
      'revoked': ('REVOKED', 'slash', '#a40e26'), 'suspended': ('SUSPENDED', 'triangle', '#7d4e00')}
ST['unknown'] = ('STATE UNKNOWN', 'triangle', '#424a53')
word, shape, colour = ST.get(state, (t(state.upper(), 16) or '?', 'triangle', '#424a53'))
DEN = {'blocked': ('BLOCKED', 'cross', '#ffebe9', '#a40e26'), 'logged': ('LOGGED', 'triangle', '#fff8c5', '#7d4e00'),
       'rule': ('RULE', 'dash', '#f6f8fa', '#424a53')}
den = list(L.get('denials') or [])
UNDO = {'no': 0, 'with-effort': 1, 'yes': 2}
den.sort(key=lambda d: UNDO.get(d.get('undo'), 1))  # irreversible first when the review says so; stable otherwise
def review_rows():
    rv = L.get('reviews', {}) or {}
    rows = []
    for r in ['jml', 'abp', 'security', 'accountant']:
        v = rv.get(r)
        if isinstance(v, dict):
            res = str(v.get('result', '')) + ('; then ' + str(v['result_after_follow_up']) if v.get('result_after_follow_up') else ''); who = v.get('reviewer_id') or v.get('reviewer') or ''; ref = (v.get('source') or {}).get('commit') or v.get('source_commit') or ''
        else:
            v = str(v or 'missing'); m = re.match(r'^(.*?)\s*\(([^()]*)\)\s*$', v)  # '<commit> (pass)' or '<repo> <commit> (pass)'
            head, res = (m.group(1), m.group(2)) if m else ('', v)
            hp = head.split(); ref = hp[-1] if hp else ''; who = ' '.join(hp[:-1])
        low = res.lower()
        # L3: 'condition' is checked before 'pass'; a pass after follow-up shows both steps.
        if 'after follow-up' in low or re.search(r'condition.*then pass', low) or re.search(r'\bpass(?: \(|, )conditions? met [0-9a-f]{7,40}', low): k = 'then'  # gen 11: accountant's re-check form
        elif 'condition' in low: k = 'cond'
        elif low.startswith('pass'): k = 'pass'
        else: k = 'no'
        rows.append((r, k, res, who, ref[:12], 'stand-in' in low or 'stand-in' in str(who)))
    return rows
if out == '--short':
    print(f"LICENCE TO OPERATE: {t(L.get('agent', '?'), 80)} gen {L.get('generation', '?')}  {word}" + ('' if '--state' in a else ' (no ledger state given: check the ledger)'))
    print(f"issued {t(L.get('issued_at', ''), 40)} by {t(str(L.get('issued_by', '')).split(' (')[0], 60)}; valid until {t(L.get('valid_until', ''), 60)}")
    if link: print(f"licence: {link}")
    print('NOT ALLOWED:' if den else 'NOT ALLOWED: none listed on this licence (issued before denials); ABP rules still apply')
    for d in den: print(f"  [{d.get('state', '?')}] {t(d.get('area', ''), 40)}: {t(d.get('pattern', ''), 80)}  ({', '.join(map(str, d.get('ids', [])))})")
    print('Check the ledger before a critical action; act only if issued and halt is null.')
    sys.exit(0)

W = 1200; LW = 430; RX = LW + 40; RW = W - RX - 32
parts = []
def text(x, y, s, size=15, weight='normal', fill='#1f2328', anchor='start', mono=False):
    ff = ' font-family="SFMono-Regular, Menlo, Consolas, monospace"' if mono else ''
    parts.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}"{ff}>{e(s)}</text>')
def icon(kind, cx, cy, r, col, bg='none'):
    s = f'stroke="{col}" stroke-width="{max(2, r / 4):.1f}" stroke-linecap="round" stroke-linejoin="round"'
    if kind == 'tick': parts.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{bg}" {s}/><path fill="none" d="M{cx - r * .45},{cy} L{cx - r * .1},{cy + r * .4} L{cx + r * .5},{cy - r * .35}" {s}/>')
    elif kind == 'cross': parts.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{bg}" {s}/><path fill="none" d="M{cx - r * .4},{cy - r * .4} L{cx + r * .4},{cy + r * .4} M{cx + r * .4},{cy - r * .4} L{cx - r * .4},{cy + r * .4}" {s}/>')
    elif kind == 'triangle': parts.append(f'<path fill="none" d="M{cx},{cy - r} L{cx + r},{cy + r * .8} L{cx - r},{cy + r * .8} Z" {s}/><path fill="none" d="M{cx},{cy - r * .35} L{cx},{cy + r * .2} M{cx},{cy + r * .5} L{cx},{cy + r * .52}" {s}/>')
    elif kind == 'clock': parts.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{bg}" {s}/><path fill="none" d="M{cx},{cy - r * .55} L{cx},{cy} L{cx + r * .4},{cy + r * .25}" {s}/>')
    elif kind == 'slash': parts.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{bg}" {s}/><path fill="none" d="M{cx - r * .7},{cy + r * .7} L{cx + r * .7},{cy - r * .7}" {s}/>')
    else: parts.append(f'<path fill="none" d="M{cx - r * .6},{cy} L{cx + r * .6},{cy}" {s}/>')
def wrap(x, y, s, width, size=14, fill='#1f2328', lh=19, maxl=4, mono=False):
    lines = textwrap.wrap(t(s, 600), width) or ['']
    if len(lines) > maxl: lines = lines[:maxl - 1] + [t(' '.join(lines[maxl - 1:]), width)]
    for i, ln in enumerate(lines): text(x, y + i * lh, ln, size, 'normal', fill, mono=mono)
    return y + lh * len(lines)
def label(x, y, s): text(x, y, s.upper(), 12, 'bold', '#57606a')

# ---- state band: fixed position and height, nothing can push it
parts.append(f'<rect x="0" y="0" width="{W}" height="110" fill="{colour}"/>')
icon(shape, 70, 55, 30, '#ffffff')
text(118, 66, word, 40, 'bold', '#ffffff')
text(W - 32, 46, 'LICENCE TO OPERATE', 18, 'bold', '#ffffff', 'end')
text(W - 32, 76, t(L.get('account', ''), 40), 15, 'normal', '#ffffff', 'end')

# ---- left column: who, validity
y = 160
gen = L.get('generation', '?')
_nm = str(L.get('agent', '?')); _fs = 26 if len(_nm) <= 30 else (22 if len(_nm) <= 36 else 18)
for _ln in textwrap.wrap(_nm, int(LW / (_fs * 0.56)), break_on_hyphens=False) or ['?']: text(32, y, _ln, _fs, 'bold'); y += _fs + 8
y += 44 - (_fs + 8)
parts.append(f'<rect x="32" y="{y - 30}" width="120" height="40" rx="8" fill="#1f2328"/>')
text(92, y - 3, f'gen {gen}', 22, 'bold', '#ffffff', 'middle'); y += 34
sess = str(L.get('session', '')).rsplit('/', 1)[-1]
label(32, y, 'Session'); y += 20; text(32, y, t(sess, 44), 13, mono=True); y += 28
k = L.get('agent_key') or {}
label(32, y, 'Agent key'); y += 20
if k:
    text(32, y, f"signing {t(k.get('signing_fingerprint', ''), 30)}", 13, mono=True); y += 19
    y = wrap(32, y, f"{k.get('repository', '')}@{str(k.get('commit', ''))[:12]}", 46, 13, '#424a53', 18, 2, True)
    y = wrap(32, y, str(k.get('file', '')), 46, 13, '#424a53', 18, 2, True)
else:
    text(32, y, 'not named (licence issued before key binding)', 13, fill='#7d4e00'); y += 19
y += 16
label(32, y, 'Parent'); y += 20; y = wrap(32, y, L.get('parent', ''), 52, 13, lh=18, maxl=8) + 10
label(32, y, 'Issued by'); y += 20; y = wrap(32, y, L.get('issued_by', ''), 52, 13, lh=18, maxl=8) + 10
label(32, y, 'Issued'); y += 20; text(32, y, t(L.get('issued_at', ''), 40), 15, 'bold'); y += 28
label(32, y, 'Valid until'); y += 20; y = wrap(32, y, L.get('valid_until', ''), 52, 15, lh=20, maxl=2)
text(32, y, 'valid for this session only', 13, fill='#57606a'); y += 28
label(32, y, 'Check live before acting'); y += 20
ck = L.get('check')
# default ledger: the licensed agent's own account (cl-N prefix), not one twin's; b.* agents are account B (cl-2)
_acc = str(L.get('agent', '')).split('.')[0]; _acc = 'cl-2' if _acc in ('b', 'maestro') or not _acc.startswith('cl-') else _acc
ledger = (ck.get('ledger') if isinstance(ck, dict) else None) or f'Site__Agent__Licence-to-Operate site/factory/dinis-cruz/{_acc}/licence-to-operate/ledger.json (dev)'
y = wrap(32, y, ledger if isinstance(ledger, str) else json.dumps(ledger), 52, 12, '#0550ae', 17, 3, True)
text(32, y, 'This image says nothing about now.', 12, fill='#57606a'); y += 18
yl = y

# ---- right column: reviews, conditions, not allowed, protection
y = 150
parts.append(f'<line x1="{LW + 12}" y1="140" x2="{LW + 12}" y2="{max(yl, 600)}" stroke="#d0d7de" stroke-width="1"/>')
label(RX, y, 'Reviews'); y += 12
RS = {'pass': ('PASS', 'tick', '#116329', '#dafbe1'), 'then': ('CONDITIONS, THEN PASS', 'tick', '#116329', '#dafbe1'), 'cond': ('CONDITIONS', 'triangle', '#7d4e00', '#fff8c5'), 'no': ('MISSING / FAIL', 'cross', '#a40e26', '#ffebe9')}
for r, kk, res, who, ref, standin in review_rows():
    w_, ic, fg, bg = RS[kk]
    parts.append(f'<rect x="{RX}" y="{y}" width="{RW}" height="34" rx="6" fill="{bg}" stroke="{fg}" stroke-opacity=".5"/>')
    icon(ic, RX + 20, y + 17, 9, fg)
    text(RX + 40, y + 22, r.upper(), 14, 'bold')
    text(RX + 170, y + 22, w_, 13, 'bold', fg)
    text(RX + (360 if kk == 'then' else 300), y + 22, t((who + ' ' if who else '') + ('stand-in ' if standin else '') + (res if kk != 'pass' or len(res) > 4 else ''), 44), 13, fill='#424a53')
    text(RX + RW - 12, y + 22, ref, 13, 'normal', '#424a53', 'end', mono=True)
    y += 40
y += 16
cond = L.get('conditions') or []
label(RX, y, f'Conditions ({len(cond)})'); y += 22
for c in cond:
    c = c.get('ref', json.dumps(c)) if isinstance(c, dict) else c
    text(RX, y, '•', 14); y = wrap(RX + 16, y, c, 96, 13, lh=18, maxl=3) + 6
y += 12
label(RX, y, 'Not allowed: reachable, not permitted (ABP)'); y += 12
if den:
    for d in den[:12]:
        lab, ic, bg, fg = DEN.get(d.get('state'), DEN['rule'])
        parts.append(f'<rect x="{RX}" y="{y}" width="{RW}" height="48" rx="5" fill="{bg}" stroke="{fg}" stroke-opacity=".6"/>')
        icon(ic, RX + 18, y + 16, 8, fg)
        text(RX + 34, y + 21, lab, 11, 'bold', fg)
        text(RX + 104, y + 21, t(d.get('area', ''), 40), 14, 'bold')
        text(RX + RW - 10, y + 21, t(' '.join(map(str, d.get('ids', []))), 40), 12, 'bold', '#424a53', 'end')
        text(RX + 104, y + 40, t(d.get('pattern', ''), 84), 13)  # issue.py caps a pattern at 80 characters, so it shows in full
        y += 54
    if len(den) > 12: text(RX, y + 14, f'+{len(den) - 12} more not shown here: read denials in licence.json', 13, 'bold', '#a40e26'); y += 24
    hope = sum(1 for d in den if d.get('state') == 'rule')
    text(RX, y + 14, f'{hope} of {len(den)} rest on rule alone (no hook stops them in this repository).', 12, fill='#57606a'); y += 30
else:
    y += 18; text(RX, y, 'None listed on this licence (issued before denials); the ABP rules still apply.', 13, fill='#7d4e00'); y += 24
pr = L.get('protection')
if isinstance(pr, dict) and pr.get('reach'):
    y += 12; label(RX, y, 'Protection (ABP review)'); y += 14
    reach = max(1, int(pr.get('reach', 1))); bw = RW
    def bar(n, col, yy, h=16): parts.append(f'<rect x="{RX}" y="{yy}" width="{bw * min(1, int(n) / reach):.1f}" height="{h}" fill="{col}"/>')
    bar(reach, '#eaeef2', y); bar(pr.get('mandate', 0), '#8c959f', y); bar(pr.get('used', 0), '#24292f', y + 4, 8)
    y += 32
    text(RX, y, f"reach {pr.get('reach')}  ·  mandate {pr.get('mandate')}  ·  used {pr.get('used')}  ·  excess {pr.get('excess', '?')}  ·  stopped {pr.get('excess_stopped', pr.get('stopped', '?'))}", 13, fill='#424a53'); y += 24
yr = y

# ---- proof line
y = max(yl, yr) + 24
parts.append(f'<line x1="32" y1="{y - 12}" x2="{W - 32}" y2="{y - 12}" stroke="#d0d7de"/>')
sha = hashlib.sha256(raw).hexdigest()
_ik = ((L.get('issuer') or {}).get('key') or {}) if isinstance(L.get('issuer'), dict) else {}
_rx = re.search(r'sha256:[0-9a-f]{16}', str(L.get('issued_by', '')))
issuer_fp = _ik.get('signing_fingerprint') or (_rx.group(0) + ' (read from issued_by text)' if _rx else 'not named')
text(32, y + 8, f"licence.json sha256 {sha[:16]}   ·   issuer signing {issuer_fp}", 12, 'normal', '#424a53', mono=True); y += 26
if not link: text(32, y, 'no link given: fetch licence.json at its commit to check', 12, 'normal', '#7d4e00'); y += 17
if link:
    for ln in textwrap.wrap(link, 130)[:3]: text(32, y, ln, 12, 'normal', '#0550ae', mono=True); y += 17
text(32, y + 4, 'Rendered from licence.json by tools/lto-render.py. The picture is not the proof: the signed licence.json and the ledger are.', 12, 'normal', '#57606a'); y += 30
svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{y}" viewBox="0 0 {W} {y}" font-family="Helvetica, Arial, sans-serif">'
       f'<rect width="{W}" height="{y}" fill="#ffffff" stroke="{colour}" stroke-width="4"/>' + ''.join(parts) + '</svg>\n')
open(out, 'w').write(svg); print('svg', out)
if png:
    js = ("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({deviceScaleFactor:2});"
          f"await p.goto({json.dumps('file://' + os.path.abspath(out))});const s=await p.$('svg');await s.screenshot({{path:{json.dumps(os.path.abspath(png))}}});await b.close();}})();")
    r = subprocess.run(['node', '-e', js], capture_output=True, text=True)
    if r.returncode != 0: print('png failed (SVG still written):', r.stderr[-300:]); sys.exit(0)
    # ABP R13 (cl-2.abp gen 5, Site__Agent__ABP 2c625db, 8 Dec 2026): at most 500 KB per file in Git. A larger PNG is reduced
    # to a 256-colour palette (same size in pixels); if it is still over, it is removed and the run fails: vault it instead (R12).
    LIMIT = 500 * 1024
    if os.path.getsize(png) > LIMIT:
        from PIL import Image
        Image.open(png).convert('RGB').quantize(colors=256, method=Image.Quantize.MEDIANCUT).save(png, optimize=True)
    if os.path.getsize(png) > LIMIT: os.remove(png); sys.exit(f'png over 500 KB even after palette reduction: removed; vault it (R12, R13)')
    print('png', png, os.path.getsize(png), 'bytes')
