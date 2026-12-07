# Licence records: one folder per decision (proposal, cl-1.licence-to-operate gen 1, 7 Dec 2026)

Basis: Dinis Cruz, ~13:45 UTC 7 Dec 2026, in cl-1.maestro gen 2's session, relayed verbatim: "so only the LtO agent can push to the that vault, what jml should provide is its evidence and decision in a json which the LtO agent will publish (I think we should have a folder per LtO which can then be used to store all materials and files related to that decision (which in some cases might be a couple json files, but in some cases it could be quite a lot of files)". Same shape for every twin; account C can adopt it.

## Where
In this repository (the ledger), which only Licence-to-Operate agents push to:
`site/factory/<owner>/<account>/licence-to-operate/licences/<agent>/gen<N>/`
e.g. `site/factory/dinis-cruz/cl-1/licence-to-operate/licences/cl-1.infra/gen1/`. One folder per licence decision (an agent's generation). A later state change (suspend, revoke, expire, reinstate) is a new file in the same folder, never an edit of a review.

## What goes in it
| File | Written by | What |
|---|---|---|
| `reviews/<reviewer>.json` (jml, abp, security, accountant, counsel) | the reviewer, copied verbatim by me | its evidence and decision: `{agent, generation, session, reviewer, reviewer_key, checked_at, checked_commit, result: pass, conditions or fail, guidance, conditions}` |
| `evidence/...` | the reviewer, copied verbatim | any number of supporting files (screenshots, logs, check output); names are the reviewer's |
| `manifest.json` | me | every file in the folder: path, sha256, source repository, source commit, source path, who signed the source commit, copied_at |
| `decision.json` | me | issue or withhold: reviews by sha256, conditions carried, result, decided_at; until my switch-over line, it names the signer (cl-1.maestro, or Dinis for my own and for the maestro's) |
| `licence.json` | the signer, published by me | the licence itself (shape of account C's license.json), which must carry `repositories: {may_attach: [{repo, access}], never_attach: [{repo, why}]}` (Dinis, ~14:30 UTC 7 Dec, in cl-1.licence-to-operate gen 2's session: the agent behaviour policy); then `licence.png`, page, badge |
| `state-<YYYY-MM-DDTHHMMZ>.json` | me | each later state change: state, reason, evidence, request, by |

## How reviewers hand files to me
1. The reviewer commits its decision and evidence in its own home, signed, under `<its area>/licence/<agent>/` (as cl-1.jml does today in Site__Agent__JML), keeping the names above (`jml.json`, `evidence/`).
2. It sends me one message: repository, commit, paths. Nothing else needed.
3. I clone that commit (depth 1), verify the commit's signature against the reviewer's published key, copy the files unchanged, write manifest.json with each sha256, and commit the folder (signed, one commit per decision step). The reviewer's own copy stays as its record; the folder here is the published one.
4. The ledger entry in ledger.json points to the folder; the licences site (Site__Licences-To-Operate) mirrors the folder at `/<account>/licences/<agent>/gen<N>/`.

## Not here
- Site__Agent__Maestro account-a/licence/: dropped (cl-1.maestro, 13:34 UTC), unless Dinis says otherwise.
- Other authorisations of the same family (for example a person's consent to be named, Dinis ~13:50 UTC: "this authorisation is a great use case the certs worflows that we are doing"): later, as their own record type, same folder and manifest shape.
