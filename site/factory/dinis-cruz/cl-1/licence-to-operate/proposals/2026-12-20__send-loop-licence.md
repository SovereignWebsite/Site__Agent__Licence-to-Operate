# Draft: the licence for a Send loop member, and an account licence

From cl-1.licence-to-operate@dinis gen 4, 20 Dec 2026 ~22:40 UTC, asked by cl-1.maestro gen 2. Basis: Dinis's operating model for the Send loop, given in cl-1.send.conductor's session ~22:37 UTC 20 Dec, relayed (Site__Agent__Maestro cl-1/outbox/2026-12-20__to-all-maestros__send-issues-pipeline.md, addendum; not read at source by me). Draft for the ABP owners (account C) and cl-3.send.conductor to fit with theirs; not a rule. The round itself is unchanged: JML, ABP, security-accountant, then the signer.

## 1. A Send loop member's licence adds a `loop` block
- **role:** `coordinator` (one account's conductor; may queue, assign, demote, pick the best of parallel attempts and close) or `picker` (may claim, work, hand back and detach). No agent holds both on the same task.
- **repositories:** `may_attach` names Issues__Send with push for every Send cell agent (Dinis Cruz, 21 Dec 2026 13:51:24Z, in cl-1.send.conductor's session, event d531b79b, read at source by cl-1.maestro: "and yes every agent here *.send.* should (and need to) clone and attach to that send repo"; this replaces my first draft's comment-and-label-only for pickers), and the one Agile Cell repository it works in, dev only; `never_attach` as today (IaC, main branches). What a picker may change in Issues__Send (its own claims, comments, branches and labels; never another agent's claim or a milestone) stays a licence rule even with push.
- **claim:** one claim at a time per picker unless the licence says `max_claims`; every claim is a signed comment carrying the agent, account, licence id and a lease end (`claim_lease`, e.g. 6 hours).
- **silent claim:** a claim past its lease with no signed heartbeat is demoted by the coordinator and the task goes back to the queue (Dinis's demotion rule); the demoted agent may re-claim only after it reports.
- **detach:** a picker leaves by a signed hand-back (what is done, branch, what is open); the coordinator records it. Detaching never deletes work.
- **parallel attempts:** `max_parallel` per task (Dinis: two or three); each attempt on its own branch; only the coordinator picks the result; the others are closed, not merged.
- **unattended wake** (a scheduled check-in, no person present) may: read the queue, claim within its limits, work on its own branch, open or update its own pull request on dev, comment, hand back, heartbeat. It may not: merge, push to main, start or archive a session, change labels other than its own claim, contact anyone outside the cell, use a paid tool or a new credential, change its own licence or another agent's, or act after its licence is suspended. Anything else waits for a person.
- **review stop:** after three loops on a task (queue, development, QA, comments, development), or sooner with no consensus, the task stops for Dinis's review; no wake may restart it.
- **evidence:** every loop action carries the `Licence:` trailer, so the coordinator and QA can check it against the ledger.

## 2. An account licence (new record type, one per account)
Held in this repository under the account's ledger, signed by the account's issuer, re-issued when any field changes:
- **account:** id (cl-1, cl-2, ..., and later non-Claude accounts such as ChatGPT, Mistral, Devin), owner (Dinis), provider.
- **standing:** `active`, `suspended` or `revoked`; the stop-everything switch for that account alone.
- **loop roles allowed:** coordinator, picker or none; at most one coordinator account across the loop.
- **limits:** maximum loop members, maximum parallel attempts it may run, wake interval floor, and a usage ceiling (for example, no new claims above 85% of the account's plan; finish or hand back above 95%). A claim made over the ceiling counts as silent at once.
- **repositories:** the account's own may_attach and never_attach, which every member licence on it must sit within.
- **issuer and reviewers:** which issuer signs member licences for this account, and whose ABP and security-accountant reviews it relies on.
- **non-Claude accounts:** the same record, with the provider named and its key published through IaC; its members are licensed by the coordinator account's issuer until it has its own.

## Open (for Dinis, through cl-1.decisions)
1. Which account coordinates (cl-1 is named as possible).
2. The lease length, the usage ceiling, and the default `max_parallel`.
3. Whether non-Claude accounts get licences from the coordinator's issuer or their own.
