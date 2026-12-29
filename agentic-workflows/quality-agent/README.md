# Clue. Product Quality Agent · Public preview

I prototyped a local QA assistant to help a product manager check whether two product labels fit the material available for review. The agent prepares a report with citations. A person decides whether to accept or correct each finding.

## My role

I defined the evaluation question, established the manual baseline, ran the agent in Codex and reviewed the findings. I added a safeguard for incomplete inputs so that missing context would trigger human review. I used AI-assisted development to build the prototype separately from the product.

## Two human-reviewed runs

| Run and coverage | Evidence quality | Emotional language | Manual | Agent | Human check | Assisted total |
| --- | --- | --- | ---: | ---: | ---: | ---: |
| 1 · Excerpt | REVIEW | PASS | 40 s | Unmeasured | 40 s | Unknown |
| 2 · Full supplied text | PASS | REVIEW | 268 s | 123 s | 40 s | 163 s |

The table shows agent findings. PASS means the agent agreed with the product label. REVIEW means the agent flagged a question for human judgment. The reviewer then decided whether to accept or correct each finding. Both reports were accepted after human review. Acceptance can include agreement that a question needs judgment.

Run 1 tested the workflow. Candidate findings had already been discussed and the manual time was self-reported. No time comparison is possible.

In run 2, the measured steps took 105 seconds less than manual review (39.2% of the 268-second baseline). Preparation was excluded. One timed comparison cannot establish typical savings, accuracy or customer impact.

## Agent workflow

1. Inspect a fixed input to identify coverage, labels and available segments.
2. Read relevant segments and assess each label independently.
3. Locate each proposed quotation in its cited segment. Recheck failed matches.
4. Submit a candidate for structural and citation checks. Leave the decision pending for a human and measure review time separately.

### Redacted tool-call totals

Counts cover recorded QA tool invocations for the two reviewed reports only. Each call counts once. These counts exclude model turns and human actions.

| Run | Inspect | Read | Locate | Submit | Total |
| --- | ---: | ---: | ---: | ---: | ---: |
| 1 | 1 | 3 | 3 | 1 | 8 |
| 2 | 1 | 8 | 7 | 1 | 17 |
| Combined | 2 | 11 | 10 | 2 | 25 |

## From QA to Product Backlog

After human review, a separate local agent applies deterministic rules based on product-owner decisions to route accepted findings to investigation, calibration or no further action. A REVIEW flag alone never creates a defect.

Two investigation drafts passed local validation. One came from a QA finding about incomplete source coverage. The product owner discovered the author attribution issue manually and confirmed it separately. The product owner approved both investigations, adding acceptance criteria for author attribution.

All 9 backlog validation tests passed. No production changes were made and no external tickets were opened.

## Scope and limitations

The review covers only the supplied material. A matching quotation establishes wording alone. The exercise provides no independent scientific or medical verification. The two inputs differed in coverage and were reviewed by one person. A larger evaluation would need comparable inputs, independent judgments and timing that includes preparation.

## Run the fictional review in Codex

Open this standalone folder in a terminal with Python 3.9+ and a signed-in Codex CLI. Run one command from the folder root.

```sh
codex exec --ephemeral --skip-git-repo-check --sandbox workspace-write "Follow AGENTS.md to review the fictional exhibition claims from scratch. Show your evidence choices, findings and validation result."
```

Codex is the reasoning engine. It chooses segments, compares each claim with the notice and writes a fresh `candidate.json`, replacing any previous demo candidate. The fixture contains no answer key. Assessments and quotation choices can vary.

Python supplies deterministic, offline tools using only the standard library. Inspect lists claims and topics, read returns a segment, locate checks exact wording and submit validates the supplied file locally. Validation checks claim coverage, required fields, citations and pending review. It cannot judge whether a quotation supports the reasoning.

Read the generated file and decide separately whether to accept or correct each finding. PASS and REVIEW are agent judgments. Neither counts as human approval. The demo leaves `human_review` pending.

Use these commands to recheck the generated file and run the independent tests.

```sh
python3 qa_tools.py submit candidate.json
python3 -m unittest -v
```

The fictional exercise demonstrates the workflow only. It contains no product logic or original review material and cannot reproduce the historical measurements.
