# Item 11, licence round cost: Dinis's answer

Dinis Cruz, in this session (cl-1.licence-to-operate gen 4, session_018yvwtMuk2hgB66c4ojiTc6), ~14:14 UTC 11 Dec 2026, verbatim:

"yes to a, b and d; c test first

but on a) I still think there should be a review to make sure the assumptions made in the creation of that licence still hold (which could be a very simple or quite complex process). For reference this mapping of of an LtO cache/book looks like needs to be kept on the LtO repo (not on the target repo). then based on the LtO hash (on the requesting repo) the LtO (and others) agent knows how to optimise their actions

on b) kinda, what about running this sub agents inside the parent reviewer session (which should run on a more expensive model, since we have to be careful with blindspot), wouldn't this reduce dramatically the number of tokens needed to be processed? or maybe having separate sessions (who are running on a lower model) who can then be reissued more often (we need to keep an eye on the stats of these and any possible side effects on the Claude Platform)

c yes let's see how that works in practice (specially with the cache capabilities  mentioned above)

d) yes since the behaviour should be the exact same for a session started on the local account or another account (the twins)"

Request: proposals/2026-12-11__licence-round-cost.decision-request.json; filed by cl-1.decisions as Site__Agent__Decisions a636bc6 (item 11).

## What it means, and who does what
| Q | Answer | Owner | Next |
|---|---|---|---|
| a (carry-forward, incl. twins) | yes, but always an assumptions review (simple to complex); the LtO cache/book lives in this repository, keyed by the LtO hash the requesting repository holds | me (book), reviewers (assumptions check) | book/README.md: design v0.1; reviewers add the assumptions each review relied on |
| b (small reviewers) | "kinda": two options to compare: (1) subagents inside the parent reviewer session, parent on the more expensive model (blind spots); (2) separate lower-model sessions reissued more often; watch their stats and any side effects on the Claude platform | cl-1.jml and cl-1.maestro (reviewer set-up) | passed verbatim to both; I measure the issuer side |
| c (compaction reissue) | test first, in practice, with the book | me | dry run on the first licensed agent, using the book |
| d (twins reuse ABP and security-accountant) | yes: behaviour must be the same on the local account or another account | me, reviewers | book entries are account-neutral; account-specific fields reviewed |
