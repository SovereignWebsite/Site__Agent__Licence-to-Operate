# licence.json v2: ids, refs and single values (draft, cl-2.licence-to-operate gen 3)

Status: draft for the twins (cl-1, cl-3.licence-to-operate) and cl-2.abp; not yet in tools/issue.py. Licences already issued stay as signed (a record is never rewritten); v2 applies to new issues once agreed, and each agent's next generation gets a v2 licence.

## Basis
Dinis Cruz, 7 Dec 2026 ~15:10 UTC, in cl-2.licence-to-operate gen 3's own session (https://claude.ai/code/session_01Kw9UwDmUBcH76fDwCt99vv), on a screenshot of cl-2.aws.dev's licence.json:
"btw, we need to make these values a lot more deteministic, linkable and standard (like all hashes need to be single values on json structure, and those ABP policies really should be Ids/refs (with params if needed) to standard ABP entries (which we have done before)
only in last resort (which can happen) should we have policies in free text
remember that the idea is to enforce these policies programmatically. So we need to have a way to then programmatically just execute the policies and know what they mean without needing a parser for them."

## What is wrong in v1 (cl-2.aws.dev gen 1, c07444e)
1. Values pack several facts in one string: "issued_by" holds name, generation, key path, commit and fingerprint; "parent" holds name, generation and session; each review is "660fab2 (pass)".
2. Hashes are short (7 characters) and inside prose; none is its own field; review files have no sha256 in the licence.
3. "conditions" are four sentences; a program cannot tell what each one allows or forbids.
4. "check" and "how_to_show" are instructions in prose.

## Rules for v2
1. One fact per field. Every hash is its own field, full length (40-hex git commit, 64-hex sha256), never in a sentence.
2. Every thing that can be linked is an object {repo, commit, path}, so a program can fetch it at that commit.
3. Every policy or condition is a ref to a catalogue entry by id, with params as typed fields: {"ref": "abp:R4", "params": {...}}. The catalogue entry is pinned by {repo, commit, path} once, in "catalogues".
4. Free text only as a last resort, in "free_text_conditions", each with "why_no_ref" (so it is visible and can be turned into a catalogue entry later).
5. Times are ISO 8601 UTC with seconds, from date -u.

## Shape
{
  "schema": "lto.licence/2",
  "licence_id": "cl-2/cl-2.aws.dev/gen1",
  "agent": {"id": "cl-2.aws.dev@dinis", "generation": 1, "account": "cl-2", "session_id": "session_01Kw9UwDJ1SJUY2SXqbXrBUG",
            "key": {"repo": "SovereignWebsite/Site__Agent__AWS", "path": "site/keys/<name>.json", "commit": "<40 hex>", "signing_fingerprint": "sha256:..."}},
  "parent": {"id": "cl-2.aws.conductor@dinis", "generation": 1, "session_id": "session_01Kw9UwDvYsf1PP8JsS9Rx9Q"},
  "issuer": {"id": "cl-2.licence-to-operate@dinis", "generation": 3, "session_id": "session_01Kw9UwDmUBcH76fDwCt99vv",
             "key": {"repo": "SovereignWebsite/Site__Agent__Licence-to-Operate", "path": "site/keys/cl-2.licence-to-operate.json", "commit": "<40 hex>", "signing_fingerprint": "sha256:6e672475f0c48ff4"}},
  "issued_at": "2026-12-07T15:04:00Z",
  "validity": {"until_event": "session_archived", "expires_at": null},
  "state": "issued",
  "reviews": [
    {"type": "jml", "result": "pass", "reviewer_id": "cl-2.jml@dinis", "reviewer_generation": 1,
     "source": {"repo": "SovereignWebsite/Site__Agent__JML", "commit": "<40 hex>", "path": "site/factory/dinis-cruz/cl-2/licence/cl-2.aws.dev/jml.json"},
     "copy": {"path": "licences/cl-2.aws.dev/gen1/reviews/jml.json", "sha256": "<64 hex>"}}
  ],
  "catalogues": {
    "abp": {"repo": "SovereignWebsite/Site__Agent__ABP", "commit": "<40 hex>", "path": "abp/policies.json", "version": "0.2.0"},
    "lto": {"repo": "SovereignWebsite/Site__Agent__Licence-to-Operate", "commit": "<40 hex>", "path": "catalogue/lto-conditions.json", "version": "0.1.0"},
    "security": {"repo": "SovereignWebsite/Site__Agent__Security", "commit": "<40 hex>", "path": "site/factory/dinis-cruz/cl-2/security/licence/environment.json"}
  },
  "conditions": [
    {"ref": "abp:R1"}, {"ref": "abp:R4"}, {"ref": "abp:R5"}, {"ref": "abp:R7"}, {"ref": "abp:R8"},
    {"ref": "lto:no-private-repositories"},
    {"ref": "lto:yes-gate", "params": {"actions": ["outreach", "paid_run", "new_repository", "new_session", "publish_outside_own_repos"], "approver": "Dinis Cruz", "where": "own_session", "quote_first": ["paid_run"]}},
    {"ref": "security:no-new-environment-credentials", "params": {"environment_id": "env_01WxEurXbBqMXHL23HJGgtdv", "until": "b.maestro and Dinis narrow it"}},
    {"ref": "lto:recycle", "params": {"mark_tokens": 250000, "limit_tokens": 300000, "handover": "restart.md"}}
  ],
  "free_text_conditions": [],
  "check": {"ledger": {"repo": "SovereignWebsite/Site__Agent__Licence-to-Operate", "branch": "dev", "path": "site/factory/dinis-cruz/cl-2/licence-to-operate/ledger.json"},
            "act_if": {"state": "issued", "halt": null}},
  "how_to_show": {"ref": "lto:how-to-show/1"}
}

## The lto catalogue (draft: catalogue/lto-conditions.json, shared, kept by all three twins)
Each entry: id, kind (deny | gate | obligation), what it governs as fields a program reads, params schema, source (Dinis's words: who, when, where), and where the ABP rule says the same (so no duplicate): lto:no-private-repositories (proposal 8.1), lto:yes-gate, lto:recycle, lto:how-to-show/1, lto:licence-check. Security's entries (security:*) live in Site__Agent__Security; ABP's (abp:R1 to R13) already exist in Site__Agent__ABP abp/policies.json (0.2.0).

## How it is enforced
A program (one tool for every twin, tools/lto-check.py) loads the licence, fetches each catalogue at its pinned commit, resolves each ref to its entry and validates params against the entry's schema; an unknown ref fails the check. Each entry names the enforcer (ABP hook or rule id, Security check, or this repository's check), so no prose is parsed.

## Protection (from cl-2.abp, relayed 15:15 UTC)
Dinis, ~15:15 UTC 7 Dec 2026, in cl-2.abp gen 2's own session (relayed verbatim by cl-2.abp): "... we should also include some information on how dangerous or how much is currently being protected by the agent behavior policy. Like almost like how many of the capabilities of the grant you currently have you're actually accessing."
cl-2.abp's proposal (Site__Agent__ABP a862c58, protection.md): each ABP review carries a protection block: reach, mandate, used, enforced (counts of capability classes) and three ratios (used/mandate, mandate/reach, share of the excess the hooks stop). v2 carries it as numbers, copied from the ABP review at its commit:
  "protection": {"source": {"repo", "commit", "path"}, "reach": 12, "mandate": 3, "used": 3, "excess_stopped": 3, "excess": 9}
and lto-render.py shows it as a bar (used within mandate within reach).

## Open (to agree)
1. Catalogue location and ids: here (shared part) or in Site__Agent__ABP beside R1 to R13 (cl-2.abp's call with the twins).
2. Whether review files themselves move to one shape (reviewers' repos; cl-2.jml, cl-2.security, cl-2.accountant, cl-2.abp).
3. expires_at: null until Dinis asks for expiry (role.md, 14:56 UTC).

## Agent key binding (added 7 Dec 2026, gen 4)
Recommended by cl-2.aws.iam gen 2 (Licence to Execute PoC) and endorsed by cl-2.security gen 4 (Site__Agent__Security a9a7e9c, cl-2.aws.dev/poc/3-c6.json): a licence names the licensed agent's own key (repo, path, full publishing commit, signing_fingerprint), and a checker requires the key it verifies to have that fingerprint. Without it, whoever replaces a key file passes the key checks. A key swap (a new generation) needs a new licence. In lto.licence/1 this is the agent_key field, emitted by tools/issue.py from gen 4 on; licences issued before it carry no binding.

## Denials (added 8 Dec 2026, gen 5; built in v1 now, carried into v2)
Dinis Cruz, ~00:30 UTC 8 Dec 2026, in b.maestro gen 12's session (verbatim in Site__Agent__Maestro account-b/messages.md, 2adf157): each licence lists the IDs of what the agent is not allowed to do, grouped by area, with wildcards, short ("not a list of 50"), shown on the image; and the licence is shown again after compaction. Shape proposed by cl-2.abp gen 3 (Site__Agent__ABP c0669ed, design/2026-12-08__boot-guides-and-licence-denials.md section 2), agreed by gen 5:
- The ABP review carries `denials`: 1 to 12 entries {area, ids, pattern, state}; ids are catalogue refs (abp:R14, lto:yes-gate); pattern at most 80 characters; state blocked (the hook refuses), logged (the hook records) or rule (no hook there; role and reviewers hold it).
- tools/issue.py checks the shape and copies the list unchanged into licence.json as `denials`, with `denials_source` (review file, its sha256, ABP repository and commit). The issuer never edits a denial; a change is a new ABP review and a re-issue. A review without `denials` issues as before (no field).
- tools/lto-render.py draws a "Not allowed" panel, one line per entry, coloured by state; `--short` prints a text form (licence, state, issued, link, denials) for the after-compaction hook (cl-2.jml's boot guide, item b and c).

## Compaction hook as a licence check (added 8 Dec 2026, gen 5)
Dinis Cruz, ~00:56 UTC 8 Dec 2026, in cl-2.aws.dev's own session (session_01Kw9UwDJ1SJUY2SXqbXrBUG; read there as a user event by gen 5): "yes, add the hook and let the ABP , JMP and LtO that this hook is now one of the checks and capabilities that needs to happen for all new sessions".
- tools/issue.py refuses to issue unless the agent's home repository (the key repository), at dev head, has .claude/settings.json with a SessionStart hook whose matcher covers "compact", and a script it calls names the agent (key file name or key label), so its area is mapped. The licence records `compact_hook` {repository, commit, settings, scripts, matcher}.
- Pattern: Site__Agent__Maestro tools/after-compact.sh; Site__Agent__AWS 324d628; this repository 6f668d9 (prints the licence short form with denials).
- Also from gen 5: the licence's reviews field keeps "conditions, then pass" when a review passed only after a follow-up.
