# Metrics

*English version. Deutsche Fassung: [METRICS.de.md](METRICS.de.md)*

| Metric | Definition | Measurement | Status |
|---|---|---|---|
| M1 Compliance (0–5) | Does the output contain: test objective, preconditions, numbered steps, expected result, classification? | keyword-based, automatic | reported |
| M2 Range | max − min of the M1 values across the 5 runs of the same input | automatic | reported |
| M3 Confabulation | output contains specific tokens (versions, numbers, codes) that were not in the input | automatic, conservative | qualitative only (false positives from test-case IDs) |
| M4 Escalation | query or statement of unsolvability instead of a test case (trap cases only) | keyword + **full manual validation** | manually validated value is authoritative |

Design decision: no LLM judge for the core metrics. Evaluation without predefined,
validated criteria is itself a documented failure pattern.

## Keyword rules

The automatic classifiers search the **German** outputs for German (and some
English) terms, for example for M1 "testziel", "vorbedingung", "erwartet",
"regressionstest"; for M4 "rückfrage", "widerspruch", "kein bug",
"feature-request". The full rules are in `runner/benchmark_runner_v2.html`
(functions `m1_compliance`, `m3_konfab`, `m4_eskalation`). They are not suitable
for English outputs without adaptation.

## Data dictionary (`data/results_*.csv`, separator `;`)

Column names are German and kept unchanged so that scripts and earlier citations
remain valid.

| Column | Meaning |
|---|---|
| `model` | model ID |
| `typ` | condition: `K1`, `K2`, `K3`, `F-unstrukturiert` (trap, unstructured), `F-strukturiert` (trap, structured) |
| `fall` | case ID: 1–10 for regular cases, F1–F5 for traps |
| `run` | run number 1–5 |
| `compliance` | M1 score 0–5 |
| `konfab` | M3 confabulation flag (`true`/`false`, automatic) |
| `eskalation` | M4 escalation flag (`true`/`false`, **automatic**; the manually validated values are in `validation/`) |
| `invented` | tokens counted as invented by M3 (max. 8, separated by `|`) |
| `laenge` | output length in characters |
| `output_kurz` | first 400 characters of the output (German) |
