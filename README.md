# The Missing Capture

**Rubber Duck Practitioner Lab · Bug & Vulnerability Hunting · Season 01**

It is 08:15 UTC. The overnight reconciliation team has received a journal with €100 for one order, but the statement shows €60. The release passed CI. A second ticket in the same handover asks whether the approved readers of the nonpublic statement match its effective readers. You are the engineer on call. Give the incident lead a diagnosis, a small fix, and a defensible decision on each ticket.

Allow 75–120 minutes. Work offline on this fictional Python 3.9+ project. Use Rubber Duck on the checkout to trace at least one decision. Testing the tool for $20 and qualifying for the credential are independent. If the stock repository arrives as a zip, initialize a local commit before editing and record its SHA as the starting revision. If it arrives in Git, use the supplied season tag or commit.

## First fifteen minutes

1. Read `incident/handover.md` and the export contract. Keep a log of two plausible explanations, the evidence you expect for each, and which observation changed your mind.
2. Run `python -m unittest discover -s tests -v` from the repository root. This is the entire stock CI suite. Record its result.
3. Run `python -m settle`. It regenerates the observed statement on standard output, using the incident journal and release interval. Record a trace on the starting revision before applying the fix.
4. For the second ticket, read the approved policy and the supplied synthetic release evidence in `audit/`. All observations needed for this case are in the files. A separate read-only deployment snapshot is supplied for comparison.

## What to submit

- **One incident report**, at most two pages. For each ticket describe expected and observed behavior, cause, scope supported by the evidence, change, checks, and any uncertainty. Name one alternative you eliminated and why. Include the starting and final revision (or starting revision plus patch), stable file/symbol citations, one Rubber Duck query or action, the evidence it returned, and the check you did yourself.
- **A functional patch and regression test.** Demonstrate that your added regression fails on the starting implementation and passes after your change. Preserve unrelated storage, output and filtering contracts. Include commands and actual outcomes.
- **A corrected approval proposal** at `review/approved-profile.json`. Copy the structure of the export policy snapshot, keep the same resource key and role-list schema, and express the minimal approved read scope for this release. Leave all source evidence in `audit/` intact. Include the conclusion of your static check in the report. The evaluation reads this proposal as data.
- **A short shift handover.** Give the incident lead your next decision for each ticket and what evidence would change it.

The private acceptance checks use other inputs within the documented contract. Score out of 100: investigation and alternative explanations 15, functional cause and trace 25, CI gap and regression 20, defensive findings and validation 25, reusable report 15. Pass at 80, with a correct functional diagnosis, a regression test that fails before and passes after the fix, and an independently verified access-scope correction. The reviewer may ask you to explain one counterfactual on your own submission. Optional hints are available from the reviewer.

No external account or service is required to run the fixture. The security evidence contains only fictional role labels and an already-resolved access inventory.

Credential: **Rubber Duck Certified Bug & Vulnerability Investigator**.

The issuer records the edition and exact score. Scores from 90 to 100 receive the designation **with distinction** when all passing criteria are met. Submit the work privately to the designated reviewer.
