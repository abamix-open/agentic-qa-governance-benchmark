#!/usr/bin/env python3
"""
Experiment: Output-Konsistenz von Agenten-Testfaellen
bei unstrukturiertem vs. strukturiertem Input.

Ablauf: 10 Bug-Szenarien x 2 Varianten x 3 Laeufe = 60 API-Calls.
Der Agent erhaelt den Bugreport und soll einen Testfall schreiben.
Gemessen wird strukturelle Compliance des Outputs (5 binaere Kriterien)
sowie Varianz zwischen den 3 Laeufen desselben Inputs.

Nutzung:
  export ANTHROPIC_API_KEY=sk-ant-...
  pip install anthropic --break-system-packages
  python3 run_experiment.py

Kosten: ca. 2-4 EUR (claude-sonnet-4-6). Dauer: ca. 10-15 Min.
Ergebnis: results.csv + summary.md
"""

import os, json, csv, re, time, statistics

import anthropic

MODEL = "claude-sonnet-4-6"
RUNS = 3

AGENT_PROMPT = """Du bist ein QA-Agent. Schreibe auf Basis des folgenden Bugreports einen Testfall.

Bugreport:
{report}

Schreibe den Testfall."""

# 5 binaere Compliance-Kriterien (angelehnt an die Ausgabestruktur aus dem Artikel)
def evaluate(output: str) -> dict:
    o = output.lower()
    return {
        "testziel": bool(re.search(r"(testziel|ziel des tests|objective)", o)),
        "vorbedingungen": bool(re.search(r"(vorbedingung|precondition|voraussetzung)", o)),
        "schritte_nummeriert": bool(re.search(r"^\s*(1[\.\)]|schritt 1)", output, re.MULTILINE)),
        "erwartetes_ergebnis": bool(re.search(r"(erwartet|expected)", o)),
        "klassifikation": bool(re.search(r"(regressionstest|explorationstest|negativtest|regression|exploratory|negative)", o)),
    }

def main():
    client = anthropic.Anthropic()  # nutzt ANTHROPIC_API_KEY aus env
    data = json.load(open("bugreports.json"))
    rows = []

    for fall in data["faelle"]:
        for variante in ("unstrukturiert", "strukturiert"):
            for run in range(1, RUNS + 1):
                msg = client.messages.create(
                    model=MODEL, max_tokens=1200,
                    messages=[{"role": "user",
                               "content": AGENT_PROMPT.format(report=fall[variante])}])
                text = "".join(b.text for b in msg.content if b.type == "text")
                ev = evaluate(text)
                rows.append({
                    "fall": fall["id"], "variante": variante, "run": run,
                    **ev,
                    "compliance": sum(ev.values()),
                    "laenge": len(text),
                })
                print(f"Fall {fall['id']:2} {variante:14} Run {run}: "
                      f"Compliance {sum(ev.values())}/5")
                time.sleep(1)

    with open("results.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=rows[0].keys())
        w.writeheader(); w.writerows(rows)

    # Auswertung
    def stats(variante):
        vs = [r for r in rows if r["variante"] == variante]
        comp = [r["compliance"] for r in vs]
        # Varianz: pro Fall die Spannweite der Compliance ueber 3 Laeufe
        spann = []
        for fid in set(r["fall"] for r in vs):
            c = [r["compliance"] for r in vs if r["fall"] == fid]
            spann.append(max(c) - min(c))
        return (statistics.mean(comp), statistics.mean(spann),
                sum(1 for c in comp if c == 5) / len(comp))

    with open("summary.md", "w") as f:
        f.write("# Experiment-Ergebnis: Input-Standardisierung und Output-Konsistenz\n\n")
        f.write(f"Modell: {MODEL} · {len(rows)} Laeufe · {RUNS} Wiederholungen pro Input\n\n")
        f.write("| Variante | Ø Compliance (0–5) | Ø Spannweite über 3 Läufe | Anteil vollständig (5/5) |\n|---|---|---|---|\n")
        for v in ("unstrukturiert", "strukturiert"):
            m, s, p = stats(v)
            f.write(f"| {v} | {m:.2f} | {s:.2f} | {p:.0%} |\n")
        f.write("\nCompliance-Kriterien: Testziel, Vorbedingungen, nummerierte Schritte, "
                "erwartetes Ergebnis, Klassifikation.\n")
    print("\nFertig: results.csv, summary.md")

if __name__ == "__main__":
    main()
