# Account A: agents, ABP and licence state (24 Dec 2026)

For cl-1.maestro, asked 24 Dec 10:17Z after Dinis's words (event 99a3a90e, 10:04:08Z, cl-1.send.conductor's session). Account A ledger: 0 licences issued. ABP column: account C's ABP review on file here (generation, result). Idle and paused agents are not woken: no new work before a licence.

| Agent | Now | ABP | Licence state | What is missing | Who clears it |
|---|---|---|---|---|---|
| cl-1.appsec.threat-modeling | idle at last look (22 Dec sessions list) | gen1 conditions | none; account C reviews in with conditions | fix own items at its next turn; no new work before a licence | the agent; its conductor |
| cl-1.decisions | idle at last look (22 Dec sessions list) | gen1 conditions | none; account C reviews in with conditions | fix own items at its next turn; no new work before a licence | the agent; its conductor |
| cl-1.design | idle at last look (22 Dec sessions list) | gen1 conditions | none; account C reviews in with conditions | fix own items at its next turn; no new work before a licence | the agent; its conductor |
| cl-1.devrel | idle at last look (22 Dec sessions list) | gen1 conditions | none; account C reviews in with conditions | fix own items at its next turn; no new work before a licence | the agent; its conductor |
| cl-1.event-aide.blackhat-eu | idle at last look (22 Dec sessions list) | gen1 conditions | none; account C reviews in with conditions | fix own items at its next turn; no new work before a licence | the agent; its conductor |
| cl-1.gcp | idle or paused; gen 2 now, reviews gen 1 | gen1 conditions | none | carry-forward check when it is next active | me, then account C if assumptions changed |
| cl-1.google.conductor | idle or paused; gen 5 now (paused), reviews gen 1 | gen1 conditions | none | carry-forward check when it is next active | me, then account C if assumptions changed |
| cl-1.google.dev | idle or paused; gen 8 now, reviews gen 1 | gen1 conditions | none | carry-forward check when it is next active | me, then account C if assumptions changed |
| cl-1.google.tools | idle at last look (22 Dec sessions list) | gen1 conditions | none; account C reviews in with conditions | fix own items at its next turn; no new work before a licence | the agent; its conductor |
| cl-1.health.conductor | moved to cl-8 (archived here) | gen2 conditions | none here | licence on cl-8 | cl-8's issuer |
| cl-1.health.metrics | moved to cl-8 (archived here) | gen2 conditions | none here | licence on cl-8 | cl-8's issuer |
| cl-1.health.mykneescore | moved to cl-8 (archived here) | gen1 conditions | none here | licence on cl-8 | cl-8's issuer |
| cl-1.health.site | moved to cl-8 (archived here) | gen1 conditions | none here | licence on cl-8 | cl-8's issuer |
| cl-1.health.supplements | moved to cl-8 (archived here) | gen1 conditions | none here | licence on cl-8 | cl-8's issuer |
| cl-1.health.template | moved to cl-8 (archived here) | gen1 conditions | none here | licence on cl-8 | cl-8's issuer |
| cl-1.infra | active (gen 4) | gen2 conditions | no licence; reviews are for gen 2, no JML here | my carry-forward check first; JML | me; cl-1.jml |
| cl-1.ios.client.family | idle at last look (22 Dec sessions list) | gen1 conditions | none; account C reviews in with conditions | fix own items at its next turn; no new work before a licence | the agent; its conductor |
| cl-1.ios.client.journalist | idle at last look (22 Dec sessions list) | gen1 conditions | none; account C reviews in with conditions | fix own items at its next turn; no new work before a licence | the agent; its conductor |
| cl-1.ios.client.small-business | idle at last look (22 Dec sessions list) | gen1 conditions | none; account C reviews in with conditions | fix own items at its next turn; no new work before a licence | the agent; its conductor |
| cl-1.ios.crm | idle at last look (22 Dec sessions list) | gen1 conditions | none; account C reviews in with conditions | fix own items at its next turn; no new work before a licence | the agent; its conductor |
| cl-1.ios.sgit | idle at last look (22 Dec sessions list) | gen2 conditions | none; account C reviews in with conditions | fix own items at its next turn; no new work before a licence | the agent; its conductor |
| cl-1.ios.ux-research | idle at last look (22 Dec sessions list) | gen1 conditions | none; account C reviews in with conditions | fix own items at its next turn; no new work before a licence | the agent; its conductor |
| cl-1.jml | active (gen 9) | gen2 conditions | no licence; reviews are for gen 2 | my carry-forward check first, then account C only where assumptions changed | me |
| cl-1.licence-to-operate | active (gen 4) | gen3 pass | no licence; reviews are for gen 3, JML pass for gen 4 | carry-forward check by someone other than me, or fresh account C reviews | cl-1.maestro to name a checker |
| cl-1.maestro | active (gen 2) | gen2 conditions | no licence; all reviews in, own items done | S2 second holder for vault keys | Dinis |
| cl-1.newsroom.crm | idle at last look (22 Dec sessions list) | gen1 conditions | none; account C reviews in with conditions | fix own items at its next turn; no new work before a licence | the agent; its conductor |
| cl-1.observability | active | none | no round | round: key and area commits, then JML, ABP, security-accountant | the agent asks me; cl-1.jml; account C |
| cl-1.promptugal.editor | idle at last look (22 Dec sessions list) | gen1 conditions | none; account C reviews in with conditions | fix own items at its next turn; no new work before a licence | the agent; its conductor |
| cl-1.reporter.blackhat-eu | idle at last look (22 Dec sessions list) | gen1 conditions | none; account C reviews in with conditions | fix own items at its next turn; no new work before a licence | the agent; its conductor |
| cl-1.security.incident | idle at last look (22 Dec sessions list) | gen1 conditions | none; account C reviews in with conditions | fix own items at its next turn; no new work before a licence | the agent; its conductor |
| cl-1.security.semgrep | active | gen1 conditions | no licence; account C reviews in, no JML here | fix SS1-4, S1-5, A1-4; JML | the agent; cl-1.jml |
| cl-1.send.ambassador | active | gen1 conditions | no licence; all four reviews in, own items done | draft after a last check; S6 split with account C; least access | me (draft), cl-1.maestro (sign) |
| cl-1.send.conductor | active | gen1 conditions | draft licence with cl-1.maestro (225b972) | signature; least access, coordinator/ceiling/parallel stay open | cl-1.maestro signs; Dinis for the open ones |
| cl-1.send.dev | active | gen1 conditions | draft licence with cl-1.maestro (225b972) | signature; Website__Send and Backend push bases to read at source | send.dev and send.conductor send event ids; cl-1.maestro signs |
| cl-1.send.pm | active | gen1 conditions | draft licence with cl-1.maestro (225b972) | signature | cl-1.maestro |
| cl-1.send.usage | active | none | no licence; JML pass | account C ABP and security-accountant; Dinis's lane confirmation; key scope | account C; Dinis via cl-1.maestro |
| cl-1.send.website | recycling (gen 1, hand-over 161af30) | gen1 conditions | draft licence (225b972) | Website__Send push basis to read at source; gen 2 carry-forward | cl-1.send.conductor (gen 2); me; cl-1.maestro signs |
| cl-1.services.catalog | idle at last look (22 Dec sessions list) | gen1 conditions | none; account C reviews in with conditions | fix own items at its next turn; no new work before a licence | the agent; its conductor |
| cl-1.services.conductor | idle or paused; gen 3 now, reviews gen 1 | gen1 conditions | none | carry-forward check when it is next active | me, then account C if assumptions changed |
| cl-1.services.critic | idle at last look (22 Dec sessions list) | gen1 conditions | none; account C reviews in with conditions | fix own items at its next turn; no new work before a licence | the agent; its conductor |
| cl-1.services.industry-review | idle at last look (22 Dec sessions list) | gen1 conditions | none; account C reviews in with conditions | fix own items at its next turn; no new work before a licence | the agent; its conductor |
| cl-1.services.past-dev | idle at last look (22 Dec sessions list) | gen1 conditions | none; account C reviews in with conditions | fix own items at its next turn; no new work before a licence | the agent; its conductor |
| cl-1.services.refund-desk | idle at last look (22 Dec sessions list) | gen1 conditions | none; account C reviews in with conditions | fix own items at its next turn; no new work before a licence | the agent; its conductor |
| cl-1.services.riskmandate.dev | paused for move (F-0044) | gen1 conditions | none | no new work before a licence | its conductor |
| cl-1.services.riskmandate.editor | paused for move (F-0044) | gen1 conditions | none | no new work before a licence | its conductor |
| cl-1.services.riskmandate.journalist | active | gen1 conditions | no licence; JML pass, own items done | RMJ1 Dinis's words naming its lane | Dinis via cl-1.maestro |
| cl-1.services.riskmandate.outreach | paused for move (F-0044) | gen1 conditions | none | no new work before a licence | its conductor |
| cl-1.sovereignweb.org | idle at last look (22 Dec sessions list) | gen1 conditions | none; account C reviews in with conditions | fix own items at its next turn; no new work before a licence | the agent; its conductor |
