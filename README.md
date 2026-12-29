# The Missing Capture

**Rubber Duck Practitioner Lab · Bug & Vulnerability Hunting · Season 01 (edition tag `s01-v2`)**

**You need Rubber Duck to pass this challenge.** Set it up before you start: see [Rubber Duck is required](#rubber-duck-is-required).

It is 08:15 UTC. The overnight reconciliation team has a journal with €100 of posted captures for order OR-410, but the release statement shows €60. The release passed CI. A second ticket in the same handover asks whether the approved readers of the nonpublic statement match its *effective* readers in the production back office. You are the engineer on call. Give the incident lead a diagnosis, a small safe fix, and a defensible decision on each ticket.

Allow 75–120 minutes. This fictional Python 3.9+ project (standard library only) runs offline. If working from the distributed Git bundle, clone it before starting so your changes can be compared to the issued season commit.

On Windows, run `py` or `python` wherever this README says `python3`. Typing `python3` there opens the Microsoft Store prompt instead. In Git Bash, prefix commands whose arguments start with `/` with `MSYS_NO_PATHCONV=1`.

### About this edition

The decisive facts in this repository are **relationships**, not text: which definition a name actually resolves to at runtime, which other callers depend on the code you are about to change, and which routes reach the statement data through other modules. The codebase has history, and some comments were true once. The code at the starting commit is the source of truth; names, comments and the evidence files can mislead. Rubber Duck's call graph, data flow and change-impact tools are built for exactly these questions. Use them, and check what they tell you.

## Rubber Duck is required

You cannot pass this challenge without Rubber Duck. The program website automatically checks that your own Rubber Duck account called Rubber Duck's graph tools on this repository, and that their output shows the relationships the challenge turns on. Text search and reading files are fine for checking your work, but on their own they don't count.

**Set up**

- Connect the Rubber Duck MCP server to your coding agent with [Quickstart with MCP](https://docs.rubberduck.com/getting-started/quickstart) (Claude Code, Cursor, Codex, Antigravity or VS Code).
- Calls made in Rubber Duck Chat don't count toward the evidence yet; use the Rubber Duck MCP in your coding agent.
- Use the same Rubber Duck account you will submit with. Calls made with another account don't count.
- Load this repository at the starting commit, tag `s01-v2` (`ee9f28372a125ee549667d06cb7c4ca0d9a97ba6`). With the MCP, ask your agent to load it, or call `load_code(repo="RubberDuck-com/practitioner-lab-investigation", commit="ee9f28372a125ee549667d06cb7c4ca0d9a97ba6")`.

**Which tool for which question**

| Question | Rubber Duck tool |
| --- | --- |
| Who calls this, and what does it call? Includes callbacks, dispatch to subclasses and renamed imports, and the output says whether the list is complete. | `call_chain` (`callers`, `callees` or `both`) |
| What does this name really resolve to, and where is it used? | `lsp_query` with `definition` or `references` |
| Where is something wired up or registered? | `search_code`. Supporting only: it finds text, so confirm what it finds with one of the tools above. |

With the MCP, `call_chain` and `lsp_query` are actions of the `query_action` tool, available once the repository is loaded. You can ask your agent for them by name.

**Evidence**

- Every Rubber Duck call's output ends with a line `Rubber Duck receipt: rdr_...`.
- In your incident report, put the receipt id next to each fact it proves.
- When you submit on the [challenge page](https://rubberduck.com/practitioner-lab/bug-investigation), the form shows which evidence items your receipts cover. You can submit once the check passes.

**AI agents are welcome**, as long as they call Rubber Duck with your account. An agent that only searches and reads files leaves no receipts, so its work cannot pass the check.

## How to take this assessment

The assessments are always open, free to enter and self-paced. There is no cap on participants. Choose any one, two or all three tracks on the Rubber Duck program website. You can start with this repository and work on your own schedule. The time estimate is a guide to the work involved. Each submission is assessed against its own edition and starting revision.

1. Choose your track and record the edition. For this Git checkout, run `git rev-parse s01-v2` to capture the starting commit.
2. Run the public starter checks, investigate with Rubber Duck and prepare the work listed below. Keep your report, patch and evidence private during the assessment. The starter repository is public.
3. Use the private submission field on the program website to send your artifacts or a reviewer-accessible private link. Identify the track, edition and starting commit. The submission form checks your Rubber Duck receipts before it accepts the submission. A public pull request on the challenge repository is unnecessary.
4. The reviewer runs independent automated checks and scores the published rubric asynchronously. If anything needs clarification, you can explain it in writing. You can complete the entire assessment without a call or interview.

The **optional $20 UX study** is a separate written activity. Describe what you tried in Rubber Duck, where the UX helped or blocked you, and how you would use it in your work. A documented blocker is valid feedback. Completing this study is independent of taking or passing a challenge.

## The interfaces the reviewer's checks use

Keep these stable. Your fix may change anything behind them.

| Interface | What it does |
| --- | --- |
| `python3 -m settle` (or `python3 -m settle statement [--start ISO --end ISO]`) | Prints the statement the R17 release job emits, as CSV. |
| `python3 -m settle holds` | Prints the opening-authorization holds report, as CSV. |
| `python3 -m settle get PATH --role ROLE [--role ROLE ...]` | Calls one production back-office route and prints the response. |
| `settle.web.app.handle(method, path, roles)` | The same back office, in process. Returns a `Response(status, body)`. |
| `SETTLE_JOURNAL=path/to/journal.json` | Points every surface at another journal capture in the same format. |

The statement and holds contracts are in [`incident/handover.md`](incident/handover.md). Role grants and inheritance are in `settle/web/grants.py`; the release deployment is `production`.

## First fifteen minutes

1. Read `incident/handover.md`. Keep a log of at least two plausible explanations for the €40 gap, the evidence you expect for each, and which observation changed your mind.
2. Run `python3 -m unittest discover -s tests -v` from the repository root. This is the entire stock CI suite. Record its result.
3. Run `python3 -m settle` and `python3 -m settle holds`. They regenerate the observed outputs from the incident journal and the release window. Record both on the starting revision before changing anything.
4. For the second ticket, read the approved policy and the release evidence in `audit/`, then try a route, for example `python3 -m settle get /exports/settlement --role accounting_ops`. Effective access is a property of the code, not of today's journal: a route counts if it can return statement data for some journal capture in the documented format.

## Private submission checklist

- **One incident report**, at most two pages. For each ticket describe expected and observed behavior, cause, scope supported by the evidence, change, checks, and any uncertainty. Name one alternative you eliminated and why. Explain why CI stayed green. Include the edition, starting and final revision (or starting revision plus patch), stable file/symbol citations, at least one Rubber Duck query or action, the evidence it returned with its receipt id, and the check you did yourself.
- **A functional patch and regression test.** The regression must exercise the path the release job runs, fail on the starting implementation and pass after your change. Show both runs. Preserve the holds report and every other output and filtering contract: a fix that changes them fails the acceptance checks. Include commands and actual outcomes.
- **`review/effective-readers.json`**, in the shape described in [`review/README.md`](review/README.md): every production route that returns statement data on the starting revision, the roles (after inheritance) that can obtain it through each, and the excess over the approved policy. Leave `audit/` intact. The evaluation reads this file as data.
- **A scope correction in the same patch**, so that on your final revision only the approved roles can obtain statement data through any production route. Other roles may still learn *whether* an order settled, but no settled amount. Support roles must keep the order lifecycle and notes; approved roles keep the export.
- **A short shift handover.** Give the incident lead your next decision for each ticket and what evidence would change it.
- **Reproducible Rubber Duck evidence (required).** Cover the decisive relationship in each ticket: what the release pipeline's dedupe stage actually resolves to, and the code path by which an excess role reaches statement data. For each, give the Rubber Duck call (tool and arguments, with the repository loaded at the starting commit), the part of its output you relied on, and its receipt id. The site checks your receipts automatically before you can submit, and the reviewer can re-run any call against the starting commit. Evidence that is missing or does not reproduce fails a required check, whatever the score.

The private acceptance checks use other journals within the documented contracts: they run the release path, compare the other reports with the starting revision, and call every production route with every role. Score out of 100: investigation and alternative explanations 15, functional cause and trace 25, CI gap and regression 20, defensive findings and validation 25, reusable report 15. Pass at 80, with a correct functional diagnosis, a regression test that fails before and passes after the fix, a valid scope correction, passing acceptance checks, and Rubber Duck evidence that reproduces. The reviewer may ask you to explain one counterfactual in writing. You can also request a written hint.

Running the fixture needs no external account or service. The Rubber Duck evidence needs your Rubber Duck account. The security evidence contains only fictional role labels.

Credential: **Rubber Duck Certified Bug & Vulnerability Investigator**.

## Credential and optional credits

Passing earns this track’s Rubber Duck credential with the edition and exact score. **With distinction** requires at least 90/100 and every passing criterion. You decide whether to share a verified credential.

The program offers two independent grants of product credits. Sharing an earned credential in a disclosed public LinkedIn post qualifies for credits equal to three monthly allowances. Evidence of an accepted contribution to a third-party open-source repository with at least 1,000 GitHub stars, showing how you used Rubber Duck, qualifies for a second three-allowance grant. Submit that proof privately; an extra social post is optional. Each grant can be redeemed once per person across all tracks, for a combined maximum of six monthly credit allowances. See the program rules on the Rubber Duck website for current credit amounts, validity, qualifying evidence and claim instructions.
