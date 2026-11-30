# Übersichtskarte

**Best for:** den Einstieg in ein Thema oder Ticket. Ein Eingang oben, ein kurzer Hauptweg in einer Systemgrenze, darunter bis zu drei Nebenwege als Karten. Der Leser soll in fünf Sekunden sehen: Wer startet, was passiert im System, was hängt daran.

**Not for:** Reihenfolge zwischen mehreren Akteuren (Sequence), Verzweigungslogik (Flowchart), mehr als drei Nebenwege (Architecture).

## Aufbau

| Teil | Anzahl | Treatment |
|---|---|---|
| Eingang | 1, oben mittig | `neutral` oder `ext` |
| Systemgrenze | 1 Zone, gestrichelt `6,4`, Stroke `ink @ 0.30`, Eyebrow = Systemname | – |
| Hauptweg | 1–2 Schritte, untereinander, gleiche Breite (≈280) | `hub-strong` (zählt zum Fokus-Budget), Tag `01`, `02` oben rechts |
| Nebenwege | 0–3 Karten in einer Reihe unten, gleiche Breite (≈160) | nach Besitzer: `hub`, `cms`, `ext`, `dorm` |

Budget: höchstens 6 Knoten, 6 Pfeile. Fokus = die Hauptweg-Schritte; deshalb bekommt kein Pfeil zusätzlich `accent`, außer es gibt nur einen Schritt.

## Pfeile

- Eingang → Schritt 1: gerade nach unten, gestrichelt (Anfrage von außen).
- Schritt 1 → Schritt 2: gerade nach unten, `accent`.
- Nebenwege: rechtwinklig. Linke und rechte Karte verlassen Schritt 1 an der **Seitenkante** (Mitte), laufen waagerecht nach außen, biegen einmal (`r=8`) und treten **von oben** in die Karte. Mittlere Karte: gerade aus der Unterkante des letzten Schritts.
- Externe Aufrufe in `link`, interne Nebenwege gestrichelt `muted`.
- Jeder Pfeil trägt ein Label (Versalien, ≤ 10 Zeichen), immer rechts neben dem senkrechten Stück, 8px Abstand.

## Geometrie (viewBox 1000 × 552)

| Element | x | y | w × h |
|---|---|---|---|
| Eingang | 420 | 24 | 160 × 56 |
| Zone | 320 | 128 | 360 × 200 |
| Schritt 1 / 2 | 360 | 160 / 248 | 280 × 56 |
| Karten | 40 / 420 / 800 | 392 | 160 × 72 |
| Legende | Linie y=496, Einträge y=528 | | |

Bei nur einem Schritt: Zone auf 112 Höhe kürzen, Karten und Legende um 88 nach oben schieben.

## Icons

Jede Box ein Icon (`python3 scripts/icon.py <name> <x> <y> <farbe>`), oben links (`x+8`, `y+8`, 18px), Farbe = Strichfarbe der Box. Der Name steht mittig, darunter das Sublabel in Mono.

## Examples
- `assets/example-uebersicht.html` — Chat-Anfrage im Überblick
