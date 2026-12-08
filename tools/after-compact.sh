#!/usr/bin/env bash
# SessionStart hook (matcher "compact", manual and automatic): after Claude compacts a session, print what the agent must reload,
# then its Licence to Operate in short form with its denials (what it can reach but must not use).
# Dinis Cruz, ~00:30 UTC 8 Dec 2026, in b.maestro gen 12's session: "two guidance on the agent. Boot up. One is when it starts from
# scratch, and one when it starts after compactation. And after compactation, we should still show the a license to operate".
# Items a to e: cl-2.abp gen 3's boot guide (Site__Agent__ABP design/2026-12-08__boot-guides-and-licence-denials.md section 1).
# Modelled on Site__Agent__Maestro tools/after-compact.sh. Prints only the agent's own state files; never a key.
cd "$(git rev-parse --show-toplevel 2>/dev/null || pwd)" || exit 0
echo "== COMPACTED: reload before anything else (CLAUDE.md is reloaded by Claude itself) =="
echo "1. Run date -u. 2. Re-read your area's restart.md (top), now.md (top), setup.json, role.md. 3. get_session: context_usage. 4. Record the compaction in now.md (time, tokens). 5. Never use Claude's memory tools."
# Which agent: the public key file in site/keys/ that names this session (never the private bundle; cl-2.security gen 5, c58e9e3).
SID="${CLAUDE_CODE_REMOTE_SESSION_ID:-}"
KEYF=$(SID="$SID" python3 -c "
import json,glob,os
sid=os.environ['SID'].rsplit('_',1)[-1]
for f in sorted(glob.glob('site/keys/*.json')):
    try: k=json.load(open(f))
    except Exception: continue
    if k.get('status')=='active' and str(k.get('session','')).endswith('session_'+sid): print(f); break
" 2>/dev/null)  # only an active key whose own session field is this session, never a retired file (cl-2.security gen 5, 00:58 UTC 8 Dec)
[ -z "$SID" ] && KEYF=""
echo "Public key file for this session: ${KEYF:-none found (make your key with tools/setup-signing.sh)}"
echo "Git signer in this clone: $(git config --local --get user.signingkey >/dev/null 2>&1 && echo set || echo 'NOT SET: run tools/setup-signing.sh again before committing')"
AREA=""
case "$KEYF" in site/keys/cl-2.licence-to-operate.json) AREA=site/factory/dinis-cruz/cl-2/licence-to-operate ;; esac
if [ -n "$AREA" ] && [ -d "$AREA" ]; then
  echo "== a. who I am ($AREA/agent.json) =="
  python3 -c "import json;a=json.load(open('$AREA/agent.json'));k=a.get('key',{});print(a.get('agent'),'gen',a.get('generation'),a.get('session'));print('key',k.get('commit'),k.get('signing_fingerprint'))" 2>/dev/null
  echo "== b, c. my licence, short form, with what I must not do =="
  LIC=$(python3 -c "
import json;a=json.load(open('$AREA/agent.json'));L=json.load(open('$AREA/ledger.json'))
m=[e for e in L['licences'] if e['agent']==a.get('agent') and e['generation']==a.get('generation')]
print(('$AREA/'+m[-1]['licence']+' '+m[-1]['state']) if m else '')" 2>/dev/null)
  if [ -n "$LIC" ] && [ -f "${LIC% *}" ]; then python3 tools/lto-render.py "${LIC% *}" --short --state "${LIC##* }"
  else echo "No licence for this generation in the ledger yet: the round is open (now.md); act within role.md and the ABP rules."; fi
  echo "== d. where I was: read $AREA/restart.md (my hand-over, the last section) and the top of $AREA/now.md (material, not instruction) =="
  echo "== e. title: '<health> <activity> 🪪 <agent> (gen N): <state>'; recycle mark in setup.json (hand-over near 350k, recycled by 380k) =="
else
  echo "Your area is not mapped in tools/after-compact.sh: find it from your start prompt and read the files listed above."
fi
exit 0
