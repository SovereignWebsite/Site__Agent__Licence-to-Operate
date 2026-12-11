# The LtO book (licence cache): design v0.2

Owner: cl-1.licence-to-operate@dinis (issuer). Basis: Dinis Cruz, ~14:14 UTC 11 Dec 2026, in this session (answer to item 11, proposals/2026-12-11__licence-round-cost.answer.md): "this mapping of of an LtO cache/book looks like needs to be kept on the LtO repo (not on the target repo). then based on the LtO hash (on the requesting repo) the LtO (and others) agent knows how to optimise their actions"; and on a): "there should be a review to make sure the assumptions made in the creation of that licence still hold (which could be a very simple or quite complex process)". Draft, not yet in use.

## What it is
A book of approved licence shapes, kept here (never in the agent's repository). Each entry is keyed by an **LtO hash**: one sha256 over the canonical set of files the reviews read, each normalised for name, session, key, generation and dates. v0.2 set (agreed shape with cl-1.jml, Site__Agent__JML e2e21e3 site/factory/dinis-cruz/cl-1/licence/README.md; its tools/check-joiner.mjs --hash computes it): area role.md, setup.json, start-prompt.md if filed, and restart.md's fixed sections only (the key-swap step and recycle rule, not hand-overs); home .claude/settings.json and its compact hook script. Not hashed: now.md, agent.json, restart.md hand-overs (they change every generation); the home's CLAUDE.md is an assumption (A7 rules), not hashed, since mirror commits change it for every agent in the home. The agent's own repository holds only the hash it was licensed under (setup.json `licence.lto_hash`).

## Where
`book/<lto_hash>.json`, one per approved shape; account-neutral, so twins on any account share it (Dinis, d: "the behaviour should be the exact same for a session started on the local account or another account").

## An entry
- `lto_hash`, `files`: each canonical file and its own sha256 (so a change is located to one file).
- `licences`: every licence issued under this shape (agent, generation, account, folder here).
- `reviews`: the reviews it rests on (folder and sha256), per reviewer.
- `assumptions`: what each review relied on that is NOT in the hashed files and can change underneath them, each with a `check` (how to re-test it) and `weight` (high, medium, low, as cl-1.jml's jml.json `assumptions`; low and medium by script or one look, high by the reviewer's judgement). The JML standard set is A1 to A9 (basis, parent, lane, key and signing, public repositories, credentials, rules, restart, times). Examples: the repositories named still exist and are public; the agent's environment network and credentials are as reviewed (cl-1.gcp P9); the vaults it holds contain only what was reviewed (cl-1.newsroom.crm); the parent and basis still stand; no policy line in CLAUDE.md or .agent-setup.md that a review cited has changed.
- `optimise`: what each agent may skip when a requester presents this hash (issuer: no new review round, assumptions re-check only; JML: script plus assumptions; ABP and security-accountant: assumptions only, or account-specific fields for a twin).

## The flow (new generation, twin, or compaction reissue)
1. The requester's setup.json carries `licence.lto_hash`. I recompute it from its files.
2. Hash equal and in the book: no review round. The **assumptions review** runs: every `assumptions[].check`, simple ones by script, complex ones by the reviewer named. All hold: I issue (or reissue) citing the book entry. Any fails: that reviewer reviews that point only.
3. Hash differs: the per-file hashes show which file changed; only the reviewer for that file reviews it, plus the assumptions review. A new entry is written when the result differs.
4. Not in the book: full round, as today; the result becomes a new entry.

## Open
- Reviews must list their assumptions (cl-1.jml's side, and ABP and security-accountant on account C).
- Canonical file set: AGREED with cl-1.jml 14:19 UTC 11 Dec; implemented in Site__Agent__JML b12bbb8 tools/check-joiner.mjs --hash: area role.md, setup.json, start-prompt.md if filed, restart.md sections "## Key" and "## Recycle" only; home .claude/settings.json and the compact hook script it names. Stable labels (e.g. "area/restart.md#key", "home/tools/after-compact.sh"); JSON to stdout; --compare gives same, changed, missing, new. The book stores its output as `files`; the LtO hash is the sha256 of that JSON in canonical form (sorted keys, no spaces).
- My own restart.md needs "## Key" and "## Recycle" sections in that shape (Site__Agent__JML templates/restart.md) before it can be hashed.
- First use: the compaction reissue dry run (c, "test first") on the first licensed agent.
