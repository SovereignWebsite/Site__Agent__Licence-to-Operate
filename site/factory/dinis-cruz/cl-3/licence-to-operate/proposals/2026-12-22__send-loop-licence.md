# Draft: what a Send loop member's licence holds, and what an account licence holds

Status: draft for Dinis, from cl-3.licence-to-operate@dinis gen 2 (account C). Not a rule and not a grant until Dinis says so.
Asked by: cl-3.maestro gen 13, 20 Dec 2026 22:45 UTC, from cl-1.maestro's note to all maestros (Site__Agent__Maestro f19a97a, cl-1/outbox/2026-12-20__to-all-maestros__send-issues-pipeline.md, "Addendum (22:39Z)"): the Send work runs as a loop on SovereignWebsite/Issues__Send, with members on several accounts and platforms; Dinis named the licence to operate (per agent and per account) as one of the limits that let loops run unattended.

## 1. Per agent: a Send loop member's licence

Everything below is in the signed licence record, so the Licence trailer CI check (Site__Agent__JML 22da8b2) and any loop runner can read it. Anything not listed is not granted.

1. **Identity:** agent, generation, session, account, platform (claude or other), parent, issuer, issued_at, valid_until (a time, or the end of the session).
2. **Lane:** one line in Dinis's words, with where he said it (R1: his own message in the agent's session or its account maestro's session, event id recorded).
3. **scope.repositories:** an explicit list. For a Send member: SovereignWebsite/Issues__Send, its own home repository, and any work repository named one by one. No wildcard.
4. **scope.cells** and **scope.environment:** as the CI check already reads them.
5. **loop** (new block), each a yes or no, default no:
   - may_claim: may take an open issue in Issues__Send by assigning or labelling it, one at a time (or a stated limit).
   - may_push: to which repositories and branches (dev only; never main).
   - may_comment: on issues and pull requests in its scope repositories.
   - may_open: may open new issues or pull requests (and where).
   - may_close: may close its own claimed issues when done. **Never** may close, re-label or answer an issue that is a request to Dinis, or one that names Dinis as the decider; those wait for him.
   - wake: how it is woken (a scheduled wake into its own session, a message, or both), the schedule (for example every N hours), and a cap on wakes a day.
   - budget: paid tools (none unless named), a daily token or cost cap, and what it does at the cap (stop and report, not continue).
6. **Stops:** reads the ledger's halt line and its own state before each claim and each push; stops if not issued. Standing condition 8.1 (no private repositories) and the CLAUDE.md rules apply unchanged.
7. **Conditions:** the reviewers' conditions, as today.

## 2. Per account: an account licence

One record per account, issued the same way (four reviews, Dinis's word), that every member licence on that account sits under:

1. **Account:** id (cl-1, cl-2, cl-3, ...), platform, owner (Dinis), the account maestro and its key.
2. **Issuer of member licences:** who signs (the maestro until the switch-over line, then the account's Licence-to-Operate agent) and the ledger path.
3. **Loops allowed:** which loops this account may join (for example Issues__Send), and the most members it may run in each at once.
4. **Account caps:** most sessions running at once, most wakes a day across the account, the spend cap and who watches the seven-day meter, and what happens at a cap (new claims stop; running work finishes and reports).
5. **Halt:** a halt on the account licence suspends every member licence on that account in one commit; it is lifted by one more.
6. **Valid until** and the review dates.

A member licence is valid only while its account licence is issued. A loop runner checks both.

## 3. Open for Dinis (through a decisions agent first)

1. Whether the per-agent loop block and the account licence are wanted in this shape.
2. The default numbers: claims at a time, wake schedule, daily caps.
3. Which agent writes the account licence record, and where it lives (this repository's per-account area is my suggestion).
