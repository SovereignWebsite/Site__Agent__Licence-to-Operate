# restart: cl-2.licence-to-operate@dinis

For the next generation (started by b.maestro). Read CLAUDE.md, README.md, proposal.md, then this area: role.md, setup.json, ledger.json, now.md; cl-1's licence-records.md for the folder layout.

- Gen 1 (session_01Kw9UwEBQLuKRq4bXWMM55d, 7 Dec 2026): key 6b21d5e, area, empty account B ledger.
- Gen 2 (session_01Kw9UwEjqjFAs2bvME1iVpR, from 14:49 UTC 7 Dec 2026): key swap f8934f4 (signed by gen 1). State: now.md.

## Recycle
- At 250k tokens (get_session, external_metadata.context_usage.used_tokens, checked at each turn start): ♻️ in the title and the hand-over here.
- Recycled by 300k. The successor (gen 2) is started by b.maestro; it publishes its key in place, moves mine to site/keys/retired/cl-2.licence-to-operate-gen1.json, and reads this file first.

## Hand-over from gen 1 (14:50 UTC 7 Dec 2026, at ~288k tokens, cost_usd 8.93)
Parent now: b.maestro gen 10 (https://claude.ai/code/session_01Kw9UwCDZmnbveBZZbDH8vn). Round table: now.md. Ledger: ledger.json (switch-over recorded 14:09 UTC; I am the only issuer on account B).

How I work (tools/ here, run from the repository root):
1. A reviewer messages repository, commit, path. `python3 site/factory/dinis-cruz/cl-2/licence-to-operate/tools/publish.py <owner/repo> <commit> <path> site/keys/<reviewer>.json <agent folder> gen<N> <jml|abp|security|accountant>` verifies the commit with ssh-keygen against the reviewer's key at that commit and copies the review (a re-check supersedes, the old one kept in reviews/superseded/). Security results: read `result_after_follow_up` before `result`.
2. When all four pass: `python3 .../tools/issue.py <agent folder> gen<N> "<agent id>" <session id> "<parent>" <YYYY-MM-DDTHH:MMZ>` (asserts four passes), commit signed, push dev, send the candidate its licence link (blob/<commit>/.../licence.json) and tell its parent.
3. A licensed session archived: write state-<time>.json `expired` in its folder and set the ledger entry (as b.maestro gen 9, 447afdd).

Licences: issued b.maestro gen 10 (5729c45), cl-2.aws.conductor gen 1 and cl-2.aws.iam gen 1 (96ae7d4); expired b.maestro gen 9.
Open rounds:
- cl-2.aws.dev gen 1 (session_01Kw9UwDJ1SJUY2SXqbXrBUG): JML pass (660fab2), ABP conditions (b43153f: Dinis lane confirmation in its session); Security conditions (63cbe0e: credentials_used in setup.json), Accountant conditions (fe8e603: cost line with get_session figures; note: no quote by cl-2.aws.conductor seen for starting it). cl-2.jml is also at ♻️ (hand-over ceafbc4).
- cl-2.services.conductor, cl-2.crm.conductor: only ABP open, Dinis's lane confirmation in their own sessions.
- cl-2.crm.design-agencies: JML and Security pass; ABP and Accountant to come.
- Reviewers: cl-2.jml (ABP lane-confirmation, Security pass), cl-2.accountant (ABP lane-confirmation, Security pass), cl-2.security gen 2 (needs its own round: gen 1's ABP review was of gen 1), cl-2.abp (Security pass; its ABP review by cl-3.abp via b.maestro's outbox 0321707). None has JML or Accountant reviews yet.
- Me: Security pass (705647f); ABP: Dinis to confirm my lane in my own session (a new generation should ask again); JML, Accountant not yet. My bootstrap licence is signed by b.maestro, not by me.
Not done: cl-2 records on the public mirror (ask Dinis; cl-1.licence-to-operate is keeper, not reachable from account B; b.maestro asked to route).
Reviewer sessions: cl-2.jml session_01Kw9UwCjAjjjDmN9DYymL1u, cl-2.abp session_01Kw9UwF1YJM4paFXY9np9mx, cl-2.security gen 2 session_01Kw9UwD7ebXr6uYoyFM1Qqw, cl-2.accountant session_01Kw9UwDai2UvhmsbLsMqv67.
