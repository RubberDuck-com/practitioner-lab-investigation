# The Missing Capture

**Rubber Duck Practitioner Lab · Bug & Vulnerability Hunting · Season 01**

It is 08:15 UTC. The overnight reconciliation team has received a journal with €100 for one order, but the statement shows €60. The release passed CI. A second ticket in the same handover asks whether the approved readers of the nonpublic statement match its effective readers. You are the engineer on call. Give the incident lead a diagnosis, a small fix, and a defensible decision on each ticket.

Allow 75–120 minutes. Work offline on this fictional Python 3.9+ project. Use Rubber Duck on the checkout to trace at least one decision. If working from the distributed Git bundle, clone it before starting so your changes can be compared to the issued season commit.

On Windows, run `py` or `python` wherever this README says `python3`. Typing `python3` there opens the Microsoft Store prompt instead.

## How to take this assessment

The assessments are always open, free to enter and self-paced. There is no cap on participants. Choose any one, two or all three tracks on the Rubber Duck program website. You can start with this repository and work on your own schedule. The time estimate is a guide to the work involved. Each submission is assessed against its own edition and starting revision.

1. Choose your track and record the edition. For this Git checkout, run `git rev-parse s01-async-v1` to capture the starting commit.
2. Run the public starter checks, investigate with Rubber Duck and prepare the work listed below. Keep your report, patch and evidence private during the assessment. The starter repository is public.
3. Use the private submission field on the program website to send your artifacts or a reviewer-accessible private link. Identify the track, edition and starting commit. A public pull request on the challenge repository is unnecessary.
4. The reviewer runs independent automated checks and scores the published rubric asynchronously. If anything needs clarification, you can explain it in writing. You can complete the entire assessment without a call or interview.

The **optional $20 UX study** is a separate written activity. Describe what you tried in Rubber Duck, where the UX helped or blocked you, and how you would use it in your work. A documented blocker is valid feedback. Completing this study is independent of taking or passing a challenge.

## First fifteen minutes

1. Read `incident/handover.md` and the export contract. Keep a log of two plausible explanations, the evidence you expect for each, and which observation changed your mind.
2. Run `python3 -m unittest discover -s tests -v` from the repository root. This is the entire stock CI suite. Record its result.
3. Run `python3 -m settle`. It regenerates the observed statement on standard output, using the incident journal and release interval. Record a trace on the starting revision before applying the fix.
4. For the second ticket, read the approved policy and the supplied synthetic release evidence in `audit/`. All observations needed for this case are in the files. A separate read-only deployment snapshot is supplied for comparison.

## Private submission checklist

- **One incident report**, at most two pages. For each ticket describe expected and observed behavior, cause, scope supported by the evidence, change, checks, and any uncertainty. Name one alternative you eliminated and why. Include the edition, starting and final revision (or starting revision plus patch), stable file/symbol citations, one Rubber Duck query or action, the evidence it returned, and the check you did yourself.
- **A functional patch and regression test.** Demonstrate that your added regression fails on the starting implementation and passes after your change. Preserve unrelated storage, output and filtering contracts. Include commands and actual outcomes.
- **A corrected approval proposal** at `review/approved-profile.json`. Copy the structure of the export policy snapshot, keep the same resource key and role-list schema, and express the minimal approved read scope for this release. Leave all source evidence in `audit/` intact. Include the conclusion of your static check in the report. The evaluation reads this proposal as data.
- **A short shift handover.** Give the incident lead your next decision for each ticket and what evidence would change it.

The private acceptance checks use other inputs within the documented contract. Score out of 100: investigation and alternative explanations 15, functional cause and trace 25, CI gap and regression 20, defensive findings and validation 25, reusable report 15. Pass at 80, with a correct functional diagnosis, a regression test that fails before and passes after the fix, and an independently verified access-scope correction. The reviewer may ask you to explain one counterfactual in writing. You can also request a written hint.

No external account or service is required to run the fixture. The security evidence contains only fictional role labels and an already-resolved access inventory.

Credential: **Rubber Duck Certified Bug & Vulnerability Investigator**.

## Credential and optional credits

Passing earns this track’s Rubber Duck credential with the edition and exact score. **With distinction** requires at least 90/100 and every passing criterion. You decide whether to share a verified credential.

The program offers two independent grants of product credits. Sharing an earned credential in a disclosed public LinkedIn post qualifies for credits equal to three monthly allowances. Evidence of an accepted contribution to a third-party open-source repository with at least 1,000 GitHub stars, showing how you used Rubber Duck, qualifies for a second three-allowance grant. Submit that proof privately; an extra social post is optional. Each grant can be redeemed once per person across all tracks, for a combined maximum of six monthly credit allowances. See the program rules on the Rubber Duck website for current credit amounts, validity, qualifying evidence and claim instructions.
