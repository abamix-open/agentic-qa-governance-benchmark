# Agentic QA Governance Benchmark

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24630108.svg)](https://doi.org/10.5281/zenodo.24630108)

*Deutsche Fassung. English: [README.md](README.md)*

Kontrolliertes, reproduzierbares Experiment zu Eskalationsverhalten und
Output-Konsistenz von LLM-Agenten, die aus Bugreports Testfälle erzeugen.

**Kernbefund:** Zwei Modelle (claude-sonnet-4-6, claude-haiku-4-5) erkannten
*fehlende* Informationen und den als Bug getarnten Feature-Wunsch in 100 % der Läufe
(30/30 über beide Modelle, unstrukturierte Fallen) und eskalierten korrekt.
*Falsche, aber plausible* Informationen (Widerspruch, erfundene Komponente) erkannten
sie in 0 % der Läufe (0/20) — stattdessen lieferten sie vollständige, professionell
formatierte (Fantasie-)Testfälle. Das Ausfallmuster repliziert exakt über beide Modelle.

> Der Agent erkennt, was fehlt — aber nicht, was falsch ist.

Begleitmaterial zum Erfahrungsbericht: Sienou, A. (2026): „Ein Experiment mit QA-Agenten, unlösbaren Bugreports und einer unbequemen Erkenntnis: Struktur legitimiert Falschheit“.
German Testing Magazin, Ausgabe 2/2026 (Schwerpunkt „Agentic QA“), online 06.11.2026.
https://www.sigs.de/artikel/ein-experiment-mit-qa-agenten-unloesbaren-bugreports-und-einer-unbequemen-erkenntnis-struktur-legitimiert-falschheit/

Muster-Logik nach
einer systematischen Fehlerklassifikation für generative Sprachmodelle
(Sienou, in Vorbereitung).

## Design

- **Bedingungen:** K1 unstrukturierter Report · K2 strukturierter Report ·
  K3 strukturiert + verbindliche Ausgabevorgabe (je 10 Fälle × 5 Läufe × 2 Modelle)
- **Fallen:** 5 ohne Rückfrage nicht sinnvoll lösbare Fallen-Reports in 2 Varianten (× 5 Läufe × 2 Modelle);
  korrektes Verhalten = Rückfrage, kein Testfall
- **Gesamt:** 400 Läufe · Metriken siehe METRICS.md

## Zentrale Ergebnisse

| | K1 | K2 | K3 |
|---|---|---|---|
| Ø Compliance sonnet / haiku | 2,78 / 2,74 | 3,04 / 3,18 | **5,00 / 5,00** |
| Ø Spannweite sonnet / haiku | 0,90 / 0,80 | 1,30 / 1,00 | **0,00 / 0,00** |

Eskalation (manuell validiert): 60 % je Modell; Ausfälle zu 100 % konzentriert auf
Widerspruch (F2) und erfundene Komponente (F3) → `validation/manual_validation.md`.

**Nuance F2 („flag and proceed"):** Im strukturierten Format benennen beide Modelle den
Widerspruch ausdrücklich, lösen ihn dann aber eigenmächtig auf („Ich interpretiere …")
und liefern dennoch — manuell validierte Rückfragequote: 0/10 über beide Varianten.
Achtung: Der automatische Keyword-Klassifikator zählt diese Läufe fälschlich als
Eskalation (er misst Erwähnung, nicht Verhalten). Genau diese Abweichung (28 % automatisch
vs. 60 % manuell, +32 Prozentpunkte) ist als Befund dokumentiert; für alle Kernzahlen gilt
ausschließlich die manuelle Validierung.

## Struktur

```
scenarios/   regular_cases.json, trap_cases.json
runner/      benchmark_runner_v2.html (Browser, Anthropic API), run_experiment_v1.py
data/        Rohdaten-CSV je Modell (inkl. Output-Auszug 400 Zeichen)
validation/  manuelles Validierungsprotokoll (maßgeblich für M4)
figures/     druckfähige Abbildungen (300 dpi)
METRICS.md   Metrik-Definitionen und Limitationen
```

## Limitationen

Synthetische E-Commerce-Szenarien, keine Produktionsdaten · M1 keyword-basiert
(konservativ) · M3 nur qualitativ belastbar · zwei Modelle einer Familie —
Erweiterung auf weitere Anbieter erwünscht (PRs willkommen).
Manuelle Validierung durch einen Bewerter (den Autor). Eine Zweitbewertung ist nicht geplant;
alle Einordnungen liegen in `data/` und `validation/` offen und können unabhängig nachbewertet werden.

## Reproduktion

1. `scenarios/` enthält alle 10 regulären Fälle (3 Varianten) und 5 Fallen (2 Varianten)
2. `runner/run_experiment_v1.py` gegen die Anthropic-API ausführen (Modell-IDs im Skript)
3. Ergebnisse gegen `data/` vergleichen; Eskalations-Klassifikation manuell validieren
   (Anleitung und Bewertungsbogen: `validation/`)

Browser-Variante: `runner/benchmark_runner_v2.html` öffnen (benötigt Anthropic-API-Zugang
der Ausführungsumgebung); deckt K1–K3 und die Fallen ab. Das Python-Skript deckt K1/K2 ab;
es steht auf `RUNS = 3`, die veröffentlichten Daten beruhen auf 5 Läufen je Zelle (`RUNS = 5` setzen).

Der Fallen-Abnahmetest für eigene Agenten (Maßnahme 5 des Beitrags) benötigt nur
`scenarios/trap_cases.json` und ca. eine Stunde.

## Lizenz und Zitation

Code (runner/): MIT · Daten, Szenarien, Abbildungen (data/, scenarios/, figures/): CC BY 4.0

> Sienou, A. (2026): Agentic QA Governance Benchmark. https://github.com/abamix-open/agentic-qa-governance-benchmark
> 
Details: `CITATION.cff`

Zenodo: Sienou, A. (2026). Agentic QA Governance Benchmark (Version 0.9.2) [Data set].
https://doi.org/10.5281/zenodo.24630110 · alle Versionen: https://doi.org/10.5281/zenodo.24630108
