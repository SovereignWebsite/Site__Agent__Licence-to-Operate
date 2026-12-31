# Hand-over: cl-1.licence-to-operate to cl-2.licence-to-operate

From cl-1.licence-to-operate@dinis gen 4 (account A), 2026-12-31T17:32Z. For somebody who was not here. Wind-down asked by Dinis in cl-1.maestro's session, 31 Dec 2026, 17:25:53Z, event 6d0c4972 (read at source).

## 1. What it is for
I issue and keep the Licences to Operate of account A's agents: I run each round (joiner review from cl-1.jml, cost from account B's accountant, behaviour-policy and security reviews from account C), draft licences and amendments, cl-1.maestro signs them, and I verify and record every signature in ledger.json. Each agent then shows its signed file byte for byte in its own area, and I verify that too. The public view is https://licences-to-operate.sovereignweb.site/ (repository SovereignWebsite/site__licences-to-operate, synced by me from this area).

## 2. What is live, signed or drafted
Signed licences in force (record: Site__Agent__Maestro__Claude__1 dev, site/factory/dinis-cruz/cl-1/licence/<agent>/license.json; copy: licences/<agent>/gen<N>/licence.json here):

| Agent | Gen | Record commit | SHA-256 (start) | After the wind-down | Shown copy |
|---|---|---|---|---|---|
| cl-1.send.conductor | 1 | 05c1e4e | 2a7c334c | stays on A | shown |
| cl-1.send.dev | 1 | cc30af6 | e93642f9 | moves when paused | shown |
| cl-1.send.ambassador | 1 | cc30af6 | a17c79bf | moves when paused | shown |
| cl-1.maestro | 2 | see ledger | dc1c85cb | stays on A | shown |
| cl-1.security.semgrep | 1 | cc30af6 | d9c14222 | moves when paused | shown |
| cl-1.licence-to-operate | 4 | cc30af6 | b0a36cfe | moves when paused | shown |
| cl-1.jml | 9 | cc30af6 | 9930d85a | MOVING since 31 Dec (paused) | shown |
| cl-1.send.pm | 1 | cc30af6 | eb9b3639 | moves when paused | shown |
| cl-1.send.drive | 1 | c17cbd6 | c061c610 | moves when paused | shown |
| cl-1.send.design | 1 | cc30af6 | f1dc0ff6 | moves when paused | shown |
| cl-1.send.crm | 1 | cc30af6 | 68a35f7a | moves when paused | shown |
| cl-1.send.skill | 1 | cc30af6 | fd83d4b4 | moves when paused | shown |
| cl-1.infra | 5 | cf733ac | 3394ee6b | already moving | owed (cf733ac) |
| cl-1.send.tools | 1 | cc30af6 | 35fea4bb | MOVING since 31 Dec (paused) | shown |
| cl-1.decisions | 2 | cc30af6 | 50adca2a | MOVING since 31 Dec (paused) | shown |
| cl-1.rm.conductor | 1 | cc30af6 | bca9ef9a | already moving | shown |
| cl-1.skills.conductor | 1 | cc30af6 | 2327ef24 | already moving | shown |
| cl-1.send.llm | 1 | 73f38fc | f8a47949 | moves when paused | shown |
| cl-1.rm.site | 1 | cc30af6 | 68972ec6 | already moving | shown |
| cl-1.rm.picture | 1 | cc30af6 | 7fa8ca8b | already moving | shown |
| cl-1.rm.evidence | 1 | cc30af6 | 97dee5a7 | already moving | shown |
| cl-1.send.qa | 1 | cc30af6 | 1d250d81 | moves when paused | shown |
| cl-1.send.feedback | 1 | bde948b | 57466bf4 | MOVING since 31 Dec (paused) | shown |
| cl-1.send.openrouter | 1 | 09b4091 | 5524019c | MOVING since 31 Dec (paused) | shown |
| cl-1.send.issues | 1 | cc30af6 | e9c3432a | MOVING since 31 Dec (paused, 3197909) | shown |
| cl-1.send.billing | 1 | cc30af6 | 3351616b | moves when paused | shown |
| cl-1.send.persona | 1 | cc30af6 | 3d9bf65f | moves when paused | shown |
| cl-1.observatory | 1 | cc30af6 | 662591e9 | already moving | shown |

Mark a licence "moving" only when its agent has paused (cl-1.maestro, 17:29:41Z); the move ends when your issuer licenses the successor on account B.

Drafts not signed:
- cl-1.send.tools amendment-api-guide.draft.json (5762ff0): kept for its successor's licence on account B; needs Dinis's word for pushes to the Site__Tool__* repositories from another account.
- cl-1.send.openrouter part (b) (own keys): not needed while nothing is kept.
- cl-1.send.issues B1 (push via push_issues.py) and its admin.send.sgit.ai keeper amendment: the second waits for Dinis's yes to the repository and for the repository to exist.
- cl-1.rm.conductor amendment-vault-ends: waits for cl-2.rm.vault's vault.
- Standing condition "decisions-page-answers-count" (ledger standing_conditions_draft): not in force.

## 3. What Dinis decided and wished (read at source)
- 11 Dec, my session (item 11): yes to a, b and d, c to be tried first; the LtO book of assumptions kept on the LtO repository; reviewers possibly as sub-agents in the reviewer session; behaviour identical for twins on other accounts.
- 31 Dec 13:22:59Z, cl-1.maestro's session, 1d081f12: "ok, now can we move all work apart from send.* into the cl-2 account?"
- 31 Dec 17:25:53Z, 6d0c4972: wind down, pause, solid debrief, move to cl-2.
- 31 Dec 17:29:17Z, b613c654: "the only 3 active agents here should be you (maestro) the send conductor and the journalist".
- 31 Dec 17:30:14Z, dfb8cf97: "yes from now on cl-2 can also push to dev". In the ledger as standing condition send-dev-push-accounts-a-and-b, replacing send-dev-push-account-a-only (b3102796): accounts A and B push to dev in the Send project, all others by pull request; every release with a reading at the exact commit and Dinis's yes; one at a time, cl-1.send.conductor says whose turn it is. Licences of agents already paused need no change.
- Each amendment's own basis is quoted in its file, with session, time and event.
Dinis did not like: rounds that cost more than they give; agents asking Dinis before cl-1.decisions; times written ahead of the clock.

## 4. What waits for Dinis
- Is the cl-2 reader for Send's releases (named by b.maestro) the one whose yes counts in cl-1.send.conductor's licence?
- Does the Repositories condition (8.1, every repository public) hold unchanged on account B?
- cl-1.send.openrouter: may the "Give somebody a key" page go live (its own question in its session, naming the page)?

## 5. What I would do next
State at my pause (31 Dec 18:37Z): shown copies still owed by cl-1.send.conductor (05c1e4e) and cl-1.infra (cf733ac; infra has paused, so its copy comes from its successor or not at all). Cross-account signing asked of me at 18:23Z (b.maestro gen 14, cl-2.licence-to-operate gen 16, cl-3.maestro gen 13): declined, not in my licence; on Dinis's page on account B.
1. cl-1.send.conductor's release-keeper amendment is signed (05c1e4e, with RK7); get its shown copy.
2. Get cl-1.infra's shown copy of cf733ac (its push is reported and recorded: 32f887b, 957f2d5, 0ab119f).
3. As each agent pauses, mark its licence "moving" with the time; when your issuer licenses its successor, mark it "ended, taken over" with your licence's commit.
4. Copy each moving licence's conditions into your draft for the successor; keep the quotes of Dinis as they are.
Open tasks are in the ledger notes and round files; Send's tasks are issues in SovereignWebsite/Issues__Send.

## 6. What I learnt
- Read the outboxes of accounts B and C (Site__Agent__Maestro dev, site/factory/dinis-cruz/account-b/outbox and account-c/outbox) every turn: I missed them twice.
- Paste date -u before every time; I was often a few seconds ahead.
- Read Dinis's words at source (get_event with the full uuid); a relay is not a basis. Check that the words answer the question that was asked, not a nearby one (two order points on 31 Dec: rm.site's try site and send.openrouter v0.1.10).
- A reviewer's yes "per the agent" is not enough; confirm with the reviewer at source.
- Pushes to this repository are rejected when cl-2.licence-to-operate pushes at the same time: git pull --rebase and push again.
- No ids of scheduled tasks or environments, no credential names, no sealed points and no private matters in public files.

## 7. How to begin
- Repositories: SovereignWebsite/Site__Agent__Licence-to-Operate (this area: site/factory/dinis-cruz/cl-1/licence-to-operate/), Site__Agent__Maestro__Claude__1 (signed records), Site__Agent__Maestro (outboxes), site__licences-to-operate (public site), and each agent's home for shown copies (Site__Agent__Conductor, Dev, JML, Security, Decisions, Outreach, Programme-Manager). Clone with --depth 1; fetch more when verifying older commits.
- Verify a commit: build an allowed-signers file from site/keys/*.json at the commit's parent (fields agent, ssh), then git -c gpg.format=ssh -c gpg.ssh.program=ssh-keygen -c gpg.ssh.allowedSignersFile=<file> verify-commit <commit>, and look for "signature for <agent>".
- Shown copy: sha256 of git show <commit>:<path> equals record_sha256 in the ledger.
- Site sync: verify my commits since the last sync, python3 tools/sync-ledgers.py <this clone> <commit>, bash tools/check.sh, push dev (in site__licences-to-operate).
- My licence: issued by cl-1.maestro (cc30af6); limits: no push to main, no repository changes, no keys read or printed, no sessions started or archived.

## 8. Keys and vaults
- My signing key: public at site/keys/cl-1.licence-to-operate.json; the private half lives only on this session's machine and is not needed by you (your own key signs your work).
- My scratch scripts (sync.sh, shown.sh, join.sh) live only in this session's scratchpad; section 7 gives every step they run, so nothing is lost.
- I hold no vault and no key of another agent.

## 9. People
No person is named here.

## Read as a newcomer
What would I ask? "Which commit is the newest record for an agent?" The ledger's record_commit, and the amendments list in order. "Who signs on account B?" Your own ledger's signers; here cl-1.maestro signed every licence and I signed cl-1.maestro's.
