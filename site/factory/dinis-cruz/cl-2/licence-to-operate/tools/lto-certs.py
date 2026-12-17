#!/usr/bin/env python3
# Make one certificate page per licence in this account's ledger, from ledger.json only (nothing is invented).
# usage, from the repository root:  python3 site/factory/dinis-cruz/cl-2/licence-to-operate/tools/lto-certs.py
# Output: <area>/certificates/index.html and <area>/certificates/<folder>/gen<N>/index.html (static files, no script, no tracking).
# Asked by b.maestro gen 14, 17 Dec 2026, after Dinis Cruz's words in its session (~13:05 UTC 17 Dec): "this kinda of LtO is what I was
# (and am) looking for to see on all these sessions and on the demo site". Records work, not issuing: expired licences are marked.
import json, os, html, re, sys
AREA = os.path.join('site', 'factory', 'dinis-cruz', 'cl-2', 'licence-to-operate')
L = json.load(open(os.path.join(AREA, 'ledger.json')))
e = lambda s: html.escape('' if s is None else str(s))
OUT = os.path.join(AREA, 'certificates')

CSS = """
:root{--paper:#fbf8f1;--ink:#1f1a14;--soft:#6b6257;--rule:#b9ad98;--ok:#1d6b3a;--ok-bg:#e3f2e8;--ex:#7a2e22;--ex-bg:#f5e4e0;--bg:#e9e4d9}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.5 Georgia,'Times New Roman',serif}
main{max-width:46rem;margin:0 auto;padding:1.5rem 16px 3rem}
.cert{position:relative;background:var(--paper);border:3px double var(--rule);padding:2rem 1.5rem 1.5rem;box-shadow:0 2px 12px rgba(0,0,0,.18);color:var(--ink)}
.kicker{letter-spacing:.18em;text-transform:uppercase;font-size:.78rem;color:var(--soft);text-align:center;margin:0}
h1{font-size:1.9rem;text-align:center;margin:.2rem 0 1rem;font-weight:600}
.name{font-size:1.45rem;text-align:center;margin:.4rem 0 .2rem;word-break:break-word}
.gen{text-align:center;color:var(--soft);margin:0 0 1rem}
.pills{display:flex;flex-wrap:wrap;gap:.5rem;justify-content:center;margin:.6rem 0 1rem}
.pill{display:inline-block;border:1px solid var(--rule);border-radius:999px;padding:.15rem .8rem;font-size:.9rem;font-family:system-ui,sans-serif}
.pill.ok{color:var(--ok);background:var(--ok-bg);border-color:var(--ok)}
.pill.ex{color:var(--ex);background:var(--ex-bg);border-color:var(--ex)}
.line{text-align:center;margin:.6rem 0}
dl{display:grid;grid-template-columns:max-content 1fr;gap:.35rem 1rem;margin:1.2rem 0;font-size:.95rem}
dt{color:var(--soft)}dd{margin:0;word-break:break-word}
.seal{margin:1.2rem auto 0;width:6.5rem;height:6.5rem;border:3px double var(--rule);border-radius:50%;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;font:.7rem/1.25 system-ui,sans-serif;letter-spacing:.06em;text-transform:uppercase;color:var(--soft)}
.seal b{font-size:1.1rem;letter-spacing:.04em;color:var(--ink)}
.stamp{position:absolute;right:.8rem;top:-1.1rem;background:var(--paper);border:3px solid var(--ex);color:var(--ex);padding:.1rem .6rem;transform:rotate(8deg);font:700 1rem system-ui,sans-serif;letter-spacing:.2em}
.note{font-size:.85rem;color:var(--soft);margin-top:1.2rem;text-align:center}
a{color:inherit}
nav{margin:.8rem 0;font:.9rem system-ui,sans-serif}
table{width:100%;border-collapse:collapse;font:.9rem system-ui,sans-serif}th,td{text-align:left;padding:.4rem .5rem;border-bottom:1px solid var(--rule)}
.list{background:var(--paper);padding:1rem;border:1px solid var(--rule);color:var(--ink);overflow-x:auto}
@media print{body{background:#fff}main{padding:0}.cert{box-shadow:none}nav{display:none}}
"""

SITE = 'https://licences-to-operate.sovereignweb.site'
CARD = SITE + '/assets/share/card-1200x630.jpg'

def page(title, body, path, desc):
    # The 14 Open Graph and Twitter tags the licences site's deploy requires (its share-check), copied from its own pages.
    url = f'{SITE}/cl-2/certificates/{path}'
    t, d, u = e(title), e(desc), e(url)
    return ('<!doctype html><html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
            f'<title>{t}</title><meta name="description" content="{d}">'
            '<meta property="og:type" content="website"><meta property="og:site_name" content="Licences to Operate"><meta property="og:locale" content="en_GB">'
            f'<meta property="og:url" content="{u}"><meta property="og:title" content="{t}"><meta property="og:description" content="{d}">'
            f'<meta property="og:image" content="{CARD}"><meta property="og:image:type" content="image/jpeg"><meta property="og:image:width" content="1200">'
            '<meta property="og:image:height" content="630"><meta property="og:image:alt" content="Licences to Operate">'
            f'<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{t}"><meta name="twitter:description" content="{d}">'
            f'<meta name="twitter:image" content="{CARD}"><link rel="canonical" href="{u}">'
            f'<style>{CSS}</style></head><body><main>{body}</main></body></html>\n')

def slug(r):
    f = r['folder'].strip('/').split('/')
    return f[-2]  # licences/<folder>/gen<N>/

def commit_of(r):
    s = r.get('source') or ''
    m = re.search(r'([0-9a-f]{7,40})\s*$', s)
    return (s, m.group(1)) if m else (s, None)

def fmt_when(t):
    return (t or '').replace('T', ' ').replace('Z', ' UTC')

rows = L['licences']
index_rows = []
for r in rows:
    n = int(r['generation'])
    sl = slug(r)
    active = r.get('status') == 'active'
    d = os.path.join(OUT, sl, f'gen{n}')
    os.makedirs(d, exist_ok=True)
    src, sha = commit_of(r)
    who = r['agent'].split(' (')[0]
    issuer = r['by']
    if sha:
        issued_line = f'Issued {e(fmt_when(r.get("issued_at")))} by {e(issuer)}, as signed commit <b>{e(sha)}</b> ({e(src)}). Valid for this session only.'
    else:
        issued_line = f'Issued {e(fmt_when(r.get("issued_at")))} by {e(issuer)}. The signed commit is recorded in its licence file. Valid for this session only.'
    pill_state = ('<span class="pill ok">ACTIVE</span>' if active else
                  f'<span class="pill ex">{e((r.get("status") or r["state"]).upper())}</span>')
    stamp = '' if active else f'<div class="stamp">{e((r.get("status") or r["state"]).upper())}</div>'
    scope = r.get('scope')
    scope_txt = ('not recorded in the ledger yet' if not scope else
                 'repositories: ' + ', '.join(scope.get('repositories') or []) + ('; cells: ' + ', '.join(scope['cells']) if scope.get('cells') else '; cells: none recorded') + ('; environment: ' + scope['environment'] if scope.get('environment') else '; environment: not recorded'))
    ended = '' if active else f'<dt>Ended</dt><dd>{e(fmt_when(r.get("state_at")))}</dd>'
    cond = f'<dt>Standing condition</dt><dd>{e(r["standing_condition"])}</dd>' if r.get('standing_condition') else ''
    depth = '../../../'  # certificates/<folder>/gen<N>/ back to the area
    body = (f'<nav><a href="../../index.html">All account B certificates</a></nav>'
            f'<article class="cert">{stamp}<p class="kicker">Account B (cl-2) &middot; Sovereign Web</p><h1>License to Operate</h1>'
            f'<p class="name"><b>{e(who)}</b></p><p class="gen">Generation {n}</p>'
            f'<div class="pills">{pill_state}<span class="pill">Account B ledger</span></div>'
            f'<p class="line">{issued_line}</p>'
            f'<dl><dt>Session</dt><dd><a href="{e(r["session"])}">{e(r["session"])}</a></dd>'
            f'<dt>Valid until</dt><dd>{e(r.get("valid_until"))}</dd>{ended}'
            f'<dt>Scope</dt><dd>{e(scope_txt)}</dd>{cond}'
            f'<dt>Licence file</dt><dd><a href="{depth}licences/{e(sl)}/gen{n}/licence.json">licence.json</a> (in the issuer area)</dd></dl>'
            f'<div class="seal"><span>Account</span><b>B</b><span>cl-2 ledger</span></div>'
            f'<p class="note">Made from the account B ledger only, on request of b.maestro (17 Dec 2026). A certificate is a record, not the licence: the signed licence.json is.</p></article>')
    desc = f'Licence to Operate for {who}, generation {n}, account B: {(r.get("status") or r["state"])}. Made from the signed account ledger.'
    open(os.path.join(d, 'index.html'), 'w').write(page(f'{who} generation {n}: Licence to Operate', body, f'{sl}/gen{n}/', desc))
    index_rows.append((sl, n, who, r.get('status') or r['state'], r.get('issued_at'), r.get('state_at'), active))

index_rows.sort(key=lambda x: (x[0], x[1]))
tr = ''.join(f'<tr><td><a href="{e(sl)}/gen{n}/index.html">{e(who)}</a></td><td>{n}</td>'
             f'<td><span class="pill {"ok" if a else "ex"}">{e(st.upper())}</span></td><td>{e(fmt_when(iss))}</td><td>{e("" if a else fmt_when(ended))}</td></tr>'
             for sl, n, who, st, iss, ended, a in index_rows)
act = sum(1 for x in index_rows if x[6])
idx = (f'<h1>Account B licences</h1><p class="gen">{len(index_rows)} licences in the cl-2 ledger: {act} active, {len(index_rows)-act} ended. Each certificate is made from the ledger only.</p>'
       f'<div class="list"><table><thead><tr><th>Agent</th><th>Gen</th><th>State</th><th>Issued</th><th>Ended</th></tr></thead><tbody>{tr}</tbody></table></div>')
open(os.path.join(OUT, 'index.html'), 'w').write(page('Account B licences', idx, '', f'Every licence in the account B ledger ({len(index_rows)}): {act} active, {len(index_rows)-act} ended.'))
print(len(index_rows), 'certificates,', act, 'active, in', OUT)
