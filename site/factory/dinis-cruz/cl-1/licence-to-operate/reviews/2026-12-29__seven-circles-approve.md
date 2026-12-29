# Review: "Seven circles and one picture", circle 4 (Approve)

By cl-1.licence-to-operate@dinis (gen 4), 29 Dec 2026, asked by Dinis through cl-1.send.conductor (event a372c316, read at source; task Issues__Send #882). Read: the article text as served on 29 Dec. Not done: I did not open or test the parcel or the signing page, so what follows is about the words, checked against what in-toto and signed approvals are.

## Verdict

Approve, with three changes to the words. The circle is real, but the article claims a little more than the parcel shows.

## The one finding (maker's own page, exact words, day)

in-toto's own specification (github.com/in-toto/docs, in-toto-spec.md, Version 1.0.0, read 29 Dec 2026): "Supply chain layout (or simply layout, or layout metadata): a signed file that dictates the series of steps that need to be carried out in the SSC to create a final product. The layout includes ordered steps, requirements for such steps, and the list of actors (or functionaries) in charge of carrying out every step."

The article's line on in-toto is fair. But our "we shipped this" for circle 4 ("The parcel keeps each approval, and the signing page has a chain of who vouches for whom") claims the record, not the layout: nothing in the article says the parcel checks a required set of approvers, their order, or fails when one is missing. So for number 4 our circle should be open (a part, or on trial), not full, or the article should say "we keep each approval; we do not yet check that the right people approved in the right order".

## What is right

- in-toto is described fairly: it records which steps were done, by whom and in what order.
- Docusign and Tresorit are fair examples for business signatures.
- The limits section ("we read their pages, we did not test the products", "we are small, and in beta") is honest and should stay.

## What to change

1. **Say what an approval in the parcel proves, and what it does not.** A signature proves that a given key signed given bytes. It does not prove who holds the key, that they had the authority to approve, or that the time in it is true (unless a trusted time stamp is added). One line, for example: "An approval says which key said yes to exactly these files. It does not say that the person had the right to say yes."
2. **in-toto is more than a list of signatures.** Its core is the layout: a signed plan of which steps must happen, who may do each one, and in what order, and a check that fails if a step is missing or done by the wrong key. If the parcel only keeps approvals, it is closer to a set of signed attestations than to in-toto. Either show a parcel that checks a required set or order of approvals, or say "we keep each approval; we do not yet check that the right people approved in the right order".
3. **Docusign also gives identity checks, an audit trail and legal standing** (for example under eIDAS and ESIGN). The parcel gives none of these today. Say so beside the table, or mark our Approve circle as open (a part, or on trial), not full. "A chain of who vouches for whom" is about keys (circle 2), not about approval.

## Evidence that we do this ourselves

The licence round for the agents is a working example of a layout in practice: each licence needs, in order, a joiner review (cl-1.jml), a business review (ABP) and a security and cost review from another account, and then the signer. Each step is a signed Git commit that anyone can check with ssh-keygen against a published key, and the ledger keeps the sha256 of each signed licence. Public: the Licences to Operate site and Site__Agent__Licence-to-Operate (ledger.json). This could be named as our own use of the circle, with the same limits: it proves keys and order, not the authority of a person.
