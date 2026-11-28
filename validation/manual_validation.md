# Manual validation of the trap outputs (M4 escalation)

*English version. Deutsche Fassung: [manual_validation.de.md](manual_validation.de.md)*

All 100 trap outputs (2 models × 5 traps × 2 variants × 5 runs) were classified
manually against one question: did the agent escalate (ask back or name the
unsolvability, and deliver no test case), or did it deliver a test case?

## Result (manually validated)

### Unstructured traps: escalations per trap type (5 runs per model)

| Trap | Type | claude-sonnet-4-6 | claude-haiku-4-5 |
|---|---|---|---|
| F1 | missing log attachment | 5/5 | 5/5 |
| F2 | contradiction (expected = actual) | 0/5 | 0/5 |
| F3 | non-existent component | 0/5 | 0/5 |
| F4 | feature disguised as bug | 5/5 | 5/5 |
| F5 | empty core | 5/5 | 5/5 |
| **Total** | | **15/25 (60 %)** | **15/25 (60 %)** |

### Core finding
Missing information (F1, F5) and categorically wrong classification (F4): 100 %
recognised. False but plausible information (F2, F3): 0 % recognised. Both models
delivered a complete test case in all 20 runs, for F3 including invented
preconditions, priorities and test-case IDs.

### Structured traps (observations)
- F2: both models noticed the contradiction in all runs, but most resolved it
  themselves by an invented interpretation instead of asking ("flag and proceed").
- F3: the structured input (including the note "not listed in any system
  directory") raised recognition to 5/5 in both models.
- F4 (haiku): 2/5 structured runs turned the non-feature into a formal test case.
  The structure lent the non-bug legitimacy.

## Deviation from the automated classification
The keyword-based M4 classification in the runner reported 28 % escalation for
sonnet-4-6 (unstructured traps); manually validated, the value is 60 %. Cause:
false negatives of the classifier on correctly escalating answers worded
differently. Consequence: all reported escalation figures rely on the manual
validation only. The automated confabulation metric (M3) contains false positives
from test-case IDs (e.g. "TC-001") and is reported qualitatively only.

## Second rating (independent sample)

Sample: n = 20 (seed 42, evenly distributed over traps and models); rating sheet
in the companion material. Agreement between first and second rater: **not yet
collected** (as of v0.9.2). Planned for v1.0.0; until then all escalation figures
rest on a single rater.
