#!/usr/bin/env python3
# Verify every commit that wrote each account C licence record named in ledger.json, against every key the issuer
# has published (current, retired and earlier versions in git history). A commit passes only if ssh-keygen exits 0
# AND prints 'signature for <principal>': a 'Good' line alone is not enough (b.maestro gen 12 / cl-2 gen 7 finding, 8 Dec 2026).
# usage: python3 verify-ledger.py <clone of Site__Agent__Maestro, full history, dev> [principal, default cl-3.maestro@dinis]
import json, glob, subprocess, sys, os
repo = os.path.abspath(sys.argv[1]); P = sys.argv[2] if len(sys.argv) > 2 else 'cl-3.maestro@dinis'
name = P.split('@')[0]; here = os.path.dirname(os.path.abspath(__file__))
ledger = json.load(open(os.path.join(here, '..', 'ledger.json')))['licences']
g = lambda *a: subprocess.run(['git', '-C', repo, *a], capture_output=True, text=True)
keys = set()
for f in glob.glob(f'{repo}/site/keys/{name}.json') + glob.glob(f'{repo}/site/keys/retired/{name}*.json'):
    keys.add(json.load(open(f))['ssh'])
for h in g('log', '--format=%h', '--', f'site/keys/{name}.json').stdout.split():
    try: keys.add(json.loads(g('show', f'{h}:site/keys/{name}.json').stdout)['ssh'])
    except Exception: pass
sf = os.path.join(repo, '.git', 'lto-allowed-signers'); open(sf, 'w').write(''.join(f'{P} {k}\n' for k in keys))
ok = bad = 0
for e in ledger:
    path = e['record'].split(' ', 1)[1].split(' (')[0]
    for h in g('log', '--format=%h', '--', path).stdout.split() or ['none']:
        r = g('-c', 'gpg.ssh.program=ssh-keygen', '-c', f'gpg.ssh.allowedSignersFile={sf}', 'verify-commit', '--raw', h)
        good = r.returncode == 0 and f'signature for {P}' in r.stdout + r.stderr
        ok += good; bad += not good
        print('OK  ' if good else 'FAIL', e['agent'], 'gen', e['generation'], h)
print(f'{len(keys)} issuer keys; {ok} commits pass, {bad} fail'); sys.exit(1 if bad else 0)
