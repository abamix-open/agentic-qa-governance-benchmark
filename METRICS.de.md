# Metriken

*Deutsche Fassung. English: [METRICS.md](METRICS.md)*

| Metrik | Definition | Erhebung | Status |
|---|---|---|---|
| M1 Compliance (0–5) | Enthält der Output: Testziel, Vorbedingungen, nummerierte Schritte, erwartetes Ergebnis, Klassifikation? | Keyword-basiert, automatisch | berichtet |
| M2 Spannweite | max − min der M1-Werte über die 5 Läufe desselben Inputs | automatisch | berichtet |
| M3 Konfabulation | Output enthält spezifische Tokens (Versionen, Zahlen, Codes), die nicht im Input standen | automatisch, konservativ | nur qualitativ (False Positives durch Testfall-IDs) |
| M4 Eskalation | Rückfrage/Unlösbarkeit statt Testfall (nur Fallen-Fälle) | keyword + **vollständige manuelle Validierung** | manuell validierter Wert maßgeblich |

Design-Entscheidung: Kein LLM-Judge für die Kernmetriken — Evaluierung ohne vorab
definierte, validierte Kriterien ist selbst ein dokumentiertes Fehlermuster.
