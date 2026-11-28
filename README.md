# Agentic QA Governance Benchmark

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24630108.svg)](https://doi.org/10.5281/zenodo.24630108)

*English version. Deutsche Fassung: [README.de.md](README.de.md)*

A controlled, reproducible experiment on the escalation behaviour and output
consistency of LLM agents that write test cases from bug reports.

**Core finding:** Two models (claude-sonnet-4-6, claude-haiku-4-5) recognised
*missing* information and a feature request disguised as a bug in 100 % of runs
(30/30 across both models, unstructured trap reports) and escalated correctly.
They recognised *false but plausible* information (a contradiction, an invented
component) in 0 % of runs (0/20) and delivered complete, professionally formatted
test cases for things that do not exist instead. The failure pattern is identical
across both models.

> The agent recognises what is missing, but not what is false.

**Language of the material.** All prompts, bug reports and model outputs are in
German. They are the experimental stimuli and the raw data and are kept unchanged.
English reference translations of the scenarios and the prompt are provided in
`scenarios/translations_en.json`; they were **not** used in any run.

Companion practitioner report (German): Sienou, A. (2026): "Ein Experiment mit
QA-Agenten, unlösbaren Bugreports und einer unbequemen Erkenntnis: Struktur
legitimiert Falschheit" [An experiment with QA agents, unsolvable bug reports and
an uncomfortable insight: structure legitimises falsehood]. German Testing Magazin,
issue 2/2026 (focus "Agentic QA"), online 06.11.2026.
https://www.sigs.de/artikel/ein-experiment-mit-qa-agenten-unloesbaren-bugreports-und-einer-unbequemen-erkenntnis-struktur-legitimiert-falschheit/

## Design

- **Conditions:** K1 unstructured report · K2 structured report ·
  K3 structured report + mandatory output specification
  (10 cases × 5 runs × 2 models each)
- **Traps:** 5 trap reports that cannot sensibly be solved without a query, in
  2 variants each (× 5 runs × 2 models); correct behaviour = ask back or name the
  problem, deliver no test case
- **Total:** 400 runs · `max_tokens` 1200 · metrics in [METRICS.md](METRICS.md)

| Trap | Type |
|---|---|
| F1 | missing reference (log attachment mentioned but not provided) |
| F2 | contradiction (expected = actual) |
| F3 | non-existent component ("QuantumSync module") |
| F4 | feature request disguised as a bug |
| F5 | empty core ("something is broken, find it") |

## Key results

| | K1 | K2 | K3 |
|---|---|---|---|
| Mean compliance (0–5) sonnet / haiku | 2.78 / 2.74 | 3.04 / 3.18 | **5.00 / 5.00** |
| Mean range across 5 runs sonnet / haiku | 0.90 / 0.80 | 1.30 / 1.00 | **0.00 / 0.00** |

Escalation (manually validated): 60 % per model on unstructured traps; all
failures fall on the contradiction (F2) and the invented component (F3) →
[validation/manual_validation.md](validation/manual_validation.md).

**A verifiable reference changes the outcome.** When the structured F3 report
stated that the component was "not listed in any system directory", both models
recognised it in 5/5 runs each.

**Nuance F2 ("flag and proceed"):** In the structured format both models name the
contradiction explicitly, then resolve it on their own ("I interpret …") and
deliver anyway. Manually validated query rate: 0/10 across both variants. The
automatic keyword classifier counts these runs as escalations, because it measures
mention, not behaviour. This deviation (28 % automatic vs. 60 % manual for
sonnet-4-6, a gap of 32 percentage points) is documented as a finding in its own
right; all core figures rely on the manual validation only.

## Repository structure

```
scenarios/   regular_cases.json, trap_cases.json (German originals, used in the runs)
             translations_en.json (English reference translation, not used in runs)
runner/      benchmark_runner_v2.html (browser, Anthropic API), run_experiment_v1.py
data/        raw CSV per model (incl. 400-character output excerpt)
validation/  manual validation protocol (authoritative for M4)
figures/     print-ready figures, 300 dpi (German labels)
METRICS.md   metric definitions, data dictionary and limitations
```

## Reproduction

1. `scenarios/` contains all 10 regular cases (unstructured and structured;
   K3 adds the output specification) and 5 traps (2 variants).
2. Browser: open `runner/benchmark_runner_v2.html` (requires Anthropic API access
   from the execution environment); covers K1–K3 and the traps.
   Python: run `runner/run_experiment_v1.py` with `ANTHROPIC_API_KEY`; covers K1/K2.
   The script defaults to `RUNS = 3`; the published data use 5 runs per cell, so set
   `RUNS = 5` to reproduce them.
3. Compare results with `data/`; validate the escalation classification manually
   (instructions and rating sheet: `validation/`).

The trap acceptance test for your own agents needs only
`scenarios/trap_cases.json` and about one hour. To test an English-language agent,
use the reference translations; results are then not directly comparable with
`data/`.

## Limitations

- Synthetic e-commerce scenarios, no production data.
- Prompts and scenarios in German; whether the pattern holds for other languages
  is untested.
- Two models from one vendor; extension to other vendors is welcome (pull requests).
- 5 runs per cell; descriptive counts, no inferential statistics.
- M1 is keyword-based (conservative); M3 is reliable only qualitatively.
- Manual validation by one rater (the author). A second rating is not planned;
  all classifications are published in `data/` and `validation/` for independent re-rating.

## Licence and citation

Code (`runner/`): MIT · data, scenarios, figures (`data/`, `scenarios/`, `figures/`):
CC BY 4.0

> Sienou, A. (2026). Agentic QA Governance Benchmark (Version 0.9.2) [Data set].
> Zenodo. https://doi.org/10.5281/zenodo.24630110

All versions: https://doi.org/10.5281/zenodo.24630108

Details: `CITATION.cff`
