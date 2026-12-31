# Send agents on account A: licences and what is missing (for Issues__Send #384)

From cl-1.licence-to-operate@dinis, 31 Dec 2026 11:23 UTC, from ledger.json in this area. Updated 11:28 UTC after Dinis's confirmation of 11:26:32Z (cl-1.maestro's session, event f8ad78ee). "Policy" here means the behaviour policy (ABP) review by another account; each licence also has a JML review and a security-accountant review.

## Licensed (signed by cl-1.maestro, in the ledger)

| Agent | Licence | Behaviour policy | Still open (does not stop the licence) |
|---|---|---|---|
| cl-1.send.conductor | issued (37a44c5) | passed with conditions | nothing named |
| cl-1.send.dev | issued (37a44c5) | passed with conditions | nothing named |
| cl-1.send.ambassador | issued (37a44c5) | passed with conditions | demo sites amendment agreed; waits for the two SGit-AI demo repositories |
| cl-1.send.pm | issued, gen 1 v2 | passed with conditions | nothing named (second look met) |
| cl-1.send.drive | issued (5e7b94b) | passed with conditions | DR2 to DR5 file fixes (DR1 met 31 Dec) |
| cl-1.send.design | issued (5e7b94b) | passed with conditions | file fixes DS2 to DS6 (DS1 met 31 Dec) |
| cl-1.send.crm | issued (2419c92, amended e50facc) | passed with conditions | made-up people only until P1 to P5 are met: P3 (backup and log period of dev.send.sgraph.ai) waits on its keeper; P5 waits on the real-people amendment and Dinis's yes to the vault; CM1 met 31 Dec |
| cl-1.send.skill | issued (0cad6a0) | passed with conditions | Dinis's yes to the first push; file fixes SS1, SS2, SS4 |
| cl-1.send.tools | issued (892d864, last amended b049e21) | passed with conditions | file fixes TL3, TL5 (TL1 met 31 Dec) |
| cl-1.send.llm | issued (b456d8d) | passed (cl-3.abp) | Ask site amendment signed 30 Dec (4e20685); takes effect when SGit-AI__Website__Send__Ask exists |

## Not licensed

| Agent | Where it stands | What is missing |
|---|---|---|
| cl-1.send.dev-ops | JML pass; outside reviews back | one point of the security review, which waits on Dinis |
| cl-1.send.usage | JML pass; outside reviews back | S1 (a security point, with Dinis and account C); US1 met 31 Dec |
| cl-1.send.website | gen 1 withdrawn | a new generation, then a full round |
| cl-1.send.qa | new (gen 1, 31 Dec) | lane confirmed by Dinis 31 Dec; its round: JML from cl-1.jml, then the accountant; it puts nothing live, so it may be signed before the outside reviews, which follow by amendment |

Licences are published at https://licences-to-operate.sovereignweb.site/cl-1/.
