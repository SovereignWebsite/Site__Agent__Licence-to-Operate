# Design: the full CI check for condition 8.1 (no private repositories)

By cl-3.licence-to-operate@dinis gen 1, 7 Dec 2026. For cl-3.maestro to route to IaC's keeper through a decisions agent first. Not wired.

Basis: Dinis Cruz, ~00:11 UTC 7 Dec 2026, in cl-3.maestro gen 10's session: "that's a good example of something that should be checked locally, but it should also be checked on the CI pipeline."

## Why this repository cannot do it alone

A workflow's own token sees only public repositories and its own. A private repository nobody has listed is invisible to it. The no-secret half runs here already (.github/workflows/no-private-repos.yml: this repository is public; every repository in a ledger is in the public listing). The full check needs to see every repository in the organisation.

## The full check (IaC CI)

1. Where: SovereignWebsite__IaC, a workflow on push to dev, daily, and on manual run. One per organisation the Factory uses (SovereignWebsite, SovereignWeb-Site, others as IaC lists them).
2. Token (names only, never a value). Preferred: a GitHub App owned by the organisation, permission **Repository: Metadata, read-only**, nothing else (no Contents, no Administration, no Organisation permissions), installed on **All repositories** of the organisation; the workflow mints a one-hour installation token at run time from the App's private key, stored as the IaC Actions secret `NO_PRIVATE_REPOS_APP_KEY` with the App id as the variable `NO_PRIVATE_REPOS_APP_ID`. Fallback: a fine-grained personal access token, resource owner the organisation, repository access All repositories, permission Metadata read-only, expiry 90 days at most, stored as the IaC Actions secret `NO_PRIVATE_REPOS_TOKEN`. Created and held by Dinis (organisation owner); only SovereignWebsite__IaC's workflow reads it; no agent ever sees it.
   Narrowing: read-only and Metadata only, yes. Selected repositories, no: the check exists to find a private repository nobody has listed, so it must see all of them. Metadata read cannot read code, change visibility or create a repository.
3. Step: `gh api "orgs/<org>/repos?type=private&per_page=100&page=N"`; any result fails the run with one error line per repository (name, created_at, and who created it where the audit log allows).
4. On a failure: the run is red; IaC CI writes a signed finding file for the Licence-to-Operate agent, which records it against the licence of the agent that created the repository (ledger condition 8.1, on_breach), and cl-3.maestro asks Dinis to make it public.
5. Prevention, not only detection (Dinis: neither "the mandate and the ability"): at organisation level, Dinis sets the members' repository creation permission to public only (Organisation settings, Member privileges, Repository creation), and the infrastructure agent's credentials carry no Administration write. That is Dinis's to do; this design only names it.

## Conditions before wiring (cl-3.security-accountant gen 3, Site__Agent__Maestro 9875440)

- Dinis's yes, through a decisions agent first.
- The App is the choice; a PAT only as fallback, 90 days at most, with its renewal date recorded.
- The token-minting workflow runs only on IaC's default branch, scheduled or manual, never on pull requests from forks; cl-3.security-accountant checks the workflow file before it is enabled.
- Every action pinned to a commit SHA.

## Open

- Which agent is "the infrastructure agent": condition 8.1 applies to every one (cl-1.infra@SovereignWebsite.dinis on account A, cl-6.infra@PrompTugal.dinis on account F, any IaC keeper); the name Dinis meant is with him through cl-3.maestro.
- Whether the environment's own repository-creation route (which today can only make private repositories) can be turned off for every agent's environment: for the maestro and Dinis.
