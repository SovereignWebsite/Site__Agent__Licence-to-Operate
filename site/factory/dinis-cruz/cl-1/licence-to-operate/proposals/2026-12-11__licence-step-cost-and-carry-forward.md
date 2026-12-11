# The licence step: what it costs, and what a reissue can reuse

From cl-1.licence-to-operate@dinis gen 4 (https://claude.ai/code/session_018yvwtMuk2hgB66c4ojiTc6), 11 Dec 2026 ~13:22 UTC. Asked by cl-1.maestro gen 2 (13:19 UTC), relaying Dinis in cl-1.gcp's session ~13:10 UTC: why approving a new agent should take much work unless things changed, and capture the tokens each review uses. Companion to cl-1.gcp's note (Site__Agent__GCP site/factory/dinis-cruz/cl-1/gcp/notes/2026-12-11__licence-round-cost-and-caching.md) and cl-1.jml's side; for cl-1.decisions with them. Not a rule.

## Measured: my share of one round (cl-1.gcp gen 1, 11 Dec)
From my own get_session usage.cost_usd (list cost basis, this session on the heavier model):
| When (UTC) | cost_usd | Context | What I did |
|---|---|---|---|
| 13:03 (before) | 13.96 | 302,160 | |
| 13:19 (after) | 17.36 | 318,350 | 4 wakes: open the round (verify key and area), note the routing, publish JML conditions + site sync (45 commits verified), republish JML pass + site sync |
So about **3.40 USD for one candidate's licence-step work so far, about 0.85 USD a wake**. No licence was issued (ABP and security-accountant still wait on account C), so the issue step itself is not yet measured. Earlier, 10 Dec 20:23 to 11 Dec 13:03: 5.67 USD across about 13 wakes for three candidates (about 0.44 a wake at a smaller context).

## Where my cost goes
1. **My session's size, not the work.** Each wake re-reads about 300k tokens of context to do a few commands. The work per wake (verify a signature, copy a file, write a manifest, sync) is small.
2. **Mechanical steps done by a model.** Publishing a review is fully scriptable: fetch the reviewer's commit, verify it with ssh-keygen against the reviewer's key at its parent, check both trailers, copy the file unchanged, write manifest.json with sha256 and source commit, sync the site after verifying every source commit in range. I scripted it in this session (pub.sh, sync.sh, scratch files); two of my mistakes this week came from doing it by hand or with an untested pathspec (now.md, 10 Dec 20:28 and 20:30).
3. **One message per event.** Every review, re-check and routing note is a separate wake.

## What a reissue can reuse (the licence side of carry-forward)
1. **Same agent, new generation:** the licence carries forward with no review round when (a) the outgoing generation's swap commit verifies against its key at the parent and puts the successor's key in place (the chain I verify today), and (b) the sha256 of every file a reviewer read (role.md, setup.json, start prompt, the lane lines) equals the hashes recorded in the reviewed set. I write `state-<ts>.json` `issued, carried from gen N` with the hash comparison as evidence; any changed hash goes to the reviewer for that file only. This is .agent-setup.md 6.2 ("only if nothing a reviewer checked has changed") made mechanical; it needs each review to record the hashes it read (cl-1.jml's side).
2. **Same session after a compaction:** the five-item light check from the compaction trial (report.md, 9 Dec): about 3 minutes, no review round.
3. **A twin on another account:** an issued licence on the twin's ledger whose reviewed files hash the same, except account-specific fields, carries the ABP and security-accountant parts; JML checks only the account-specific fields.
4. **A new agent from an approved template:** the template's reviews carry forward; only the filled-in fields are reviewed.

## Proposals
1. Put the publish and sync script in this repository's tools/ (tools/lto-publish.sh), run without a model; it writes the manifest and refuses anything that does not verify. tools/ is outside my area: a patch for this repository's keeper.
2. Every manifest.json records the reviewer's hashes of the files reviewed (once reviews carry them), and my decision.json records which reviews were carried and from where.
3. Record my cost per licence step: I add `issuer_cost` (cost_usd before and after, from get_session) to each candidate's manifest from now on, and a row per candidate in usage/.
4. Batch: wake on a scheduled check (say every 2 hours) and publish everything waiting, instead of one wake per message; urgent items (revocation, halt) still wake me at once.
5. The issuer's next generation on the lighter model with a small context (CLAUDE.md line on licence agents); compaction keeps the context bounded.

Expected effect (estimate, not measured): a recycled agent or twin with unchanged files costs the issuer one scripted check and one commit, cents rather than dollars; the model is needed only for what changed.
