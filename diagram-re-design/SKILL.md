---
name: diagram-re-design
description: Zeichnet ein Diagramm als eigenständige HTML-Datei mit Inline-SVG im Hub-Look (Besitzerfarben, IBM Plex, Offline-Icons). 26 Typen, u. a. Übersichtskarte, Architektur und Architektur-Delta, Exploded (z. B. AI-Agent-Stack), Sequenz, Zustand, Ablauf, Loop, Git-Graph, ER und DB-Schema, Abhängigkeiten, Quadrant, Venn, Pyramide, Fishbone. Prüft Geometrie und Barrierefreiheit per Skript und schaut das gerenderte Bild an, wenn ein Browser da ist. Verwenden, wenn ein Diagramm, Schaubild oder Ablaufbild gezeichnet werden soll, etwa für eine Lektion, ein Refinement, ein Review oder eine Notiz.
argument-hint: "<Bildfrage> · <Knoten und Kanten mit Quellen> · <Zieldatei.html>"
context: fork
model: "vertex_ai/claude-haiku-5-5[1m]"
background: false
allowed-tools:
  - Read
  - Write
  - Edit
  - Bash(python3 *)
---

# Diagram Design v1 (Hub-Look)

Auftrag: $ARGUMENTS

Du siehst den Gesprächsverlauf nicht. Alles, was du brauchst, steht im Auftrag oben und in diesem Ordner. Fehlt die Zieldatei, schreibe nach `./diagram-<slug>.html` und nenne den Pfad.

Abgeleitet aus [diagram-design](https://github.com/cathrynlavery/diagram-design) (MIT, `LICENSE-diagram-design`): Vorgehen, Typ-Referenzen, Verbindungsregeln und Prüfskripte von dort, Look aus dem my-knowledge-hub.

---

## 1. Prinzip

**Der beste Schritt ist meist Streichen.**

- Jeder Knoten ist eine eigene Idee. Zwei Knoten, die immer zusammen auftreten, sind einer.
- Jede Verbindung trägt Information. Was das Layout schon sagt, braucht keine Linie.
- `accent` ist redaktionell: 1–2 Fokus-Elemente pro Bild.
- Fertig ist das Bild, wenn nichts mehr weg kann. Zieldichte 4/10.
- **Nichts erfinden.** Jeder Knoten und jede Kante stammt aus dem Auftrag oder einer genannten Quelle. Fehlt etwas, zeichne es als `dorm` (gestrichelt) und schreibe „offen“ ins Sublabel, oder lass es weg.

Im Zweifel zeichnen, auch wenn eine Tabelle es könnte. Kein Bild nur bei reinen Listen ohne Beziehungen: nichts zu verbinden, nichts zu vergleichen. Dann melde das statt zu zeichnen.

---

## 3. Typ wählen

Erst die **Bildfrage** klären (was soll der Leser danach wissen?), dann den Typ. Lade immer die passende Referenz, bevor du zeichnest, und schau dir das Beispiel an.

| Bildfrage | Typ | Referenz | Beispiel |
|---|---|---|---|
| Wer startet, was passiert im System, was hängt dran? (Einstieg) | **Übersichtskarte** | `references/type-uebersicht.md` | `assets/example-uebersicht.html` |
| Welche Teile gibt es, wie hängen sie zusammen? | **Architecture** | `references/type-architecture.md` | `assets/example-architecture.html` |
| Was ändert sich strukturell zwischen Vorher und Nachher? (Review, Migration) | **Architecture delta** | `references/type-architecture-delta.md` | `assets/example-architecture-delta.html` |
| Was liegt in welcher Grenze oder Hülle? | **Nested** | `references/type-nested.md` | `assets/example-nested.html` |
| Welche Abstraktionsebenen bauen aufeinander auf? | **Layer stack** | `references/type-layers.md` | `assets/example-layers.html` |
| Wo läuft was: Cluster, Pods, Ports, Replikas? | **Deployment** | `references/type-deployment.md` | `assets/example-deployment.html` |
| Aus welchen Teilen besteht ein Ganzes, wie stecken sie zusammen? (z. B. AI-Agent-Stack) | **Exploded axonometric** | `references/type-exploded.md` | `assets/example-exploded.html` |
| Welche Entscheidung führt wohin? | **Flowchart** | `references/type-flowchart.md` | `assets/example-flowchart.html` |
| Wer schickt wem wann was? | **Sequence** | `references/type-sequence.md` | `assets/example-sequence.html` |
| Wer macht welchen Schritt, wo sind Übergaben? | **Swimlane** | `references/type-swimlane.md` | `assets/example-swimlane.html` |
| Welche kurze Methode, Schritt für Schritt? | **Steps** | `references/type-steps.md` | `assets/example-steps.html` |
| Welche Rolle macht was mit den Daten in jeder Station? | **Data flow** | `references/type-data-flow.md` | `assets/example-data-flow.html` |
| Was verstärkt sich im Kreis, wo sammelt sich Zustand? (z. B. Agent-Loop) | **Loop** | `references/type-loop.md` | `assets/example-loop.html` |
| Welche Zustände, welche Übergänge? | **State machine** | `references/type-state.md` | `assets/example-state.html` |
| Was geschah wann? | **Timeline** | `references/type-timeline.md` | `assets/example-timeline.html` |
| Wie laufen Branches, Merges, Hotfixes? | **Git graph** | `references/type-git-graph.md` | `assets/example-git-graph.html` |
| Was gehört unter was? | **Tree** | `references/type-tree.md` | `assets/example-tree.html` |
| Welche Entitäten, welche Beziehungen? | **ER** | `references/type-er.md` | `assets/example-er.html` |
| Welche Tabellen, Spalten, Schlüssel, Indizes? | **Database schema** | `references/type-db-schema.md` | `assets/example-db-schema.html` |
| Welche Klassen, Vererbung, Komposition? | **UML class** | `references/type-uml-class.md` | `assets/example-uml-class.html` |
| Was hängt wovon ab, wo sind Zyklen? | **Dependency graph** | `references/type-dependency.md` | `assets/example-dependency.html` |
| Wo liegt etwas auf zwei Achsen? (Priorisierung) | **Quadrant** | `references/type-quadrant.md` | `assets/example-quadrant.html` |
| Wo überschneiden sich Mengen? | **Venn** | `references/type-venn.md` | `assets/example-venn.html` |
| Welche Rangfolge oder welcher Schwund über Stufen? | **Pyramid / funnel** | `references/type-pyramid.md` | `assets/example-pyramid.html` |
| Welche Ursachen führen zu einem Fehler? | **Fishbone** | `references/type-fishbone.md` | `assets/example-fishbone.html` |
| Welche Anforderung ist durch welches Design und welchen Test gedeckt? | **Requirement traceability** | `references/type-requirement-traceability.md` | `assets/example-requirement-traceability.html` |

Weitere Beispiele: `example-architecture-containment.html`, `example-sequence-oauth.html`, `example-state-lifecycle.html`, `example-exploded-ai-stack.html`, `example-arc-diagram.html`. Galerie aller Beispiele: `assets/index.html`.

Zusatzprüfer (nach den zwei Standardskripten): Architecture delta `scripts/verify-architecture-delta.py`, Exploded `scripts/verify-exploded.py`, Dependency/Arc `scripts/verify-arc-diagram.py`.

Passen zwei Typen, nimm die dominante Achse. Zu viel für ein Bild: in Übersicht plus Detail teilen (zwei Dateien).

---

## 5. Look

Werte stehen in `references/style-guide.md`, dort nachschlagen, nicht raten. Kurz:

- **Farbe = Besitzer:** `hub` (unser Code, blau), `cms` (Konfiguration, lila), `ext` (extern, grün), `dorm` (ersetzt, Risiko, offen; gestrichelt), `neutral` (weiß, grauer Rand). `hub-strong` (2.2er Rand) ist der Fokus.
- **Pfeile:** `muted` Standard, `accent` (Hub-Blau) für den Hauptweg, `link` (grün) für Aufrufe nach extern, gestrichelt `4,3` für optional, asynchron, Rückweg.
- **Schrift:** IBM Plex Sans für Namen (600) und Titel, IBM Plex Mono für Sublabels, Eyebrows, Pfeil-Labels. Keine Serifen.
- **Icons:** offline, **nie `references/icons.md` lesen** (20 KB). Namen: `laptop server container user users robot cloud gateway database file log queue cache search api request response sync lock key alert git-branch terminal pipeline bug monitoring test docker azure kubernetes redis keycloak mysql powerbi`. Beschreibungen: `python3 scripts/icon.py --list`. Snippet holen: `python3 scripts/icon.py <name> <x> <y> <farbe>` (z. B. `server 48 176 "#0b6bcb"`), Ausgabe unverändert in die Box setzen. Ein Icon oben links (`x+8`, `y+8`, 18px), Farbe = Strichfarbe der Box. Keine Bilder von fremden Hosts.
- Kein Punktraster, keine Schatten, Radius 6 (Box), 8 (Zone), 2 (Tag).
- Type-Referenzen sagen manchmal `coral`: gemeint ist `accent`.

Type ramp (viewBox 1000 breit): Node-Name 12–13px, Sublabel 9px, Pfeil-Label 8px, Eyebrow 7px, Legende 9px.

---

## 6. Verbindungsregeln (Pflicht)

Langfassung mit Markup: `references/primitives-core.md`.

1. **Nur rechtwinklig.** Zwischen versetzten Knoten Ecken mit `r=8` (mind. `r=6`). Gerade `<line>` nur bei gleichem x oder y. Keine Diagonalen.
2. **Label-Abstand.** Jedes Pfeil-Label (≤ 14 Zeichen, Versalien) liegt auf einer deckenden `paper`-Maske, 6–10px neben seinem Strich, bei senkrechten Stücken daneben, nie auf der Linie.
3. **Keine Überlagerung.** Parallele Wege mind. 12px Abstand, bei einer einzelnen Kreuzung eine Brücke.
4. **Gefächerte Andockpunkte.** Mehrere Pfeile an einer Kante: Punkte bei `L * k / (N + 1)`, mind. 12px auseinander, mind. 8px von jeder Ecke.
5. **Kein Weg hinter einer fremden Box.** Umleiten.
6. **Maske vor Knoten.** Eine Label-Maske darf keinen später gezeichneten Knoten überdecken.

Reihenfolge im SVG: Hintergrund, Zonen, Pfeile, Labels, Knoten.

---

## 7. Layout und Budget

4px-Raster für Ursprünge, Breiten, Höhen, Abstände. Typ-spezifische Grenzen: `references/layout-budget.md`.

| Grenze | Wert |
|---|---|
| Knoten | max. 9 (Übersichtskarte: 6) |
| Pfeile | max. 12 |
| `accent`-Elemente | max. 2 |
| Anmerkungen | max. 2 (`references/primitive-annotation.md`) |

Legende als waagerechter Streifen unten mit ~60px Extra-Höhe in der viewBox, nur benutzte Einträge.

---

## 8. Ablauf

1. **Brief.** Schreibe für dich: Bildfrage, Knoten `id · Name · Besitzer · Quelle|offen`, Kanten `von → nach · Label`. Prüfe gegen §1 (streichen, nichts erfinden).
2. **Typ** nach §3, Referenz und Beispiel lesen.
3. **Zeichnen.** `assets/template.html` kopieren (oder das Beispiel, wenn es nah dran ist). Eyebrow, `<h1>`, `<title>`, `<desc>` füllen, `[diagram-slug]` durch den Dateinamen ersetzen, `min-width` des SVG = viewBox-Breite.
4. **Prüfen** (aus diesem Skill-Ordner, Pfade absolut übergeben):
   - `python3 scripts/self_check.py <datei>`
   - `python3 scripts/verify_geometry.py <datei>`
   Jeden Befund beheben, erneut prüfen.
5. **Rendern und ansehen.** Steht im Auftrag `schnell`: Schritt überspringen, „nicht visuell geprüft (schnell)“ melden. Sonst: `python3 scripts/export_png.py <datei> <tmp>/preview.png 1` in einen Temp-Ordner, PNG mit Read öffnen. Suche: abgeschnittener oder überlappender Text, Label weit weg vom eigenen Pfeil, Pfeil durch fremde Box oder ins Leere, gestapelte Pfeile, ungleiche Abstände, dichter Block neben leerer Fläche, Inhalt am viewBox-Rand, zu kleiner Text. **Nenne mindestens einen Mangel oder begründe je Punkt, warum er nicht zutrifft.** Erst umbauen (Richtung, Gruppen, kürzere Labels), dann Koordinaten schieben. Höchstens 2 Runden. Bei Zweifeln über Geometrie gilt `verify_geometry.py` vor dem Auge. Fehlt Playwright oder der Browser: Schritt überspringen und „nicht visuell geprüft“ melden.
6. **Taste Gate** (§9).

---

## 9. Taste Gate

- [ ] Bildfrage beantwortet? Reine Liste ohne Beziehungen: melden statt zeichnen.
- [ ] Kann ein Knoten, ein Pfeil, ein Label weg? Können zwei Knoten verschmelzen?
- [ ] Jeder Knoten aus dem Auftrag belegt oder als `dorm`/offen markiert?
- [ ] Jede Box genau eine Besitzerfarbe, Legende deckt genau die benutzten ab?
- [ ] `accent` auf höchstens 2 Elementen?
- [ ] Alle sechs Verbindungsregeln (§6) eingehalten, beide Skripte grün?
- [ ] Nur IBM Plex, Mono nur für Technisches, keine Fremd-Icons?
- [ ] Barrierefreiheit (§12) erfüllt?

---

## 12. Ausgabe

Eine eigenständige `.html`-Datei: CSS eingebettet (extern nur Google Fonts), SVG inline, keine externen Bilder, kein JavaScript.

Barrierefreiheit:
1. `<svg>` hat `role="img"` und `aria-labelledby="<slug>-title <slug>-desc"`.
2. `<title>` ist das erste Kind, vor `<defs>`, ≤ 60 Zeichen.
3. `<desc>` ist ein Satz über den Inhalt, nicht über die Geometrie.
4. Icons und andere Deko-SVGs tragen `aria-hidden="true"`.

**Meldung an den Aufrufer** (kurz, keine Datei-Inhalte):
- Datei: `<pfad>`
- Typ und Bildfrage in einem Satz
- Prüfung: `self_check` OK/Befunde, `verify_geometry` Anzahl Befunde, visuell geprüft ja/nein (mit benanntem Mangel und Behebung)
- Gestrichen oder als offen markiert: …

Soll das Bild in eine bestehende Seite (z. B. eine Lektion), schreibt der Aufrufer das `<svg>` aus der Datei dort hinein; die Schriften-`<link>`-Zeile muss dann auch in die Seite.
