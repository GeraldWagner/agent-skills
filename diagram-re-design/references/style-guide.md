# Style guide · Hub-Look

Einzige Quelle für Farben und Schriften. Type-Referenzen nennen Rollen (`ink`, `accent`, …); hier steht der Wert. Leitidee: **Farbe sagt, wem etwas gehört**, nicht wie wichtig es ist.

## Rollen

| Rolle | Wert | Wofür |
|---|---|---|
| `paper` | `#fffff8` | Seiten- und Diagrammhintergrund, Masken unter Labels |
| `paper-2` | `#f5f5f0` | Container, zweite Fläche |
| `surface` | `#ffffff` | Füllung neutraler Boxen |
| `ink` | `#1d1d1f` | Text, Hauptstrich |
| `ink-strong` | `#000000` | Text auf farbigen Flächen, wenn nötig |
| `muted` | `#6e6e73` | Sublabels, Standardpfeil, Legende |
| `soft` | `#6e6e73` | Zonen-Eyebrows, Randbeschriftung |
| `rule` | `rgba(29,29,31,0.12)` | Haarlinien |
| `rule-solid` | `#d2d2d7` | Rand neutraler Boxen, Grundlinien |
| `accent` | `#0b6bcb` | Fokus, höchstens 2 Elemente (= `hub-strong`) |
| `accent-tint` | `rgba(11,107,203,0.08)` | Füllung zu `accent` |
| `link` | `#1a7f37` | Aufrufe zu externen Systemen (HTTP, npm, Registry) |

Kein Punktraster, keine Schatten, keine Verläufe. Radius 6 für Boxen, 8 für Zonen, 2 für Typ-Tags.

Jedes Diagramm steht in einem Rahmen `.dg`: `1.5px solid rule`, Radius 8, auf `paper`, ohne Schatten, ohne weiße Linie (auf `paper` unsichtbar). Prüfen am gerenderten Bild.

## Besitzerfarben (Node-Treatments)

Jede Box bekommt genau eine Besitzerfarbe. Eine Legende zeigt nur die benutzten.

| Treatment | Füllung | Strich | Bedeutung |
|---|---|---|---|
| `hub-strong` (Fokus, max. 2) | `#e8f1fb` | `#0b6bcb`, 2.2 | Darum geht es: Kernstück, Brücke, empfohlener Weg |
| `hub` | `#e8f1fb` | `#0b6bcb`, 1.2 | Unser Code, unser Modul |
| `cms` | `#f3eefa` | `#5b3b8c`, 1.2 | Konfiguration im CMS |
| `ext` | `#e9f6ec` | `#1a7f37`, 1.2 | Externes System, fremdes Werkzeug, Registry |
| `dorm` | `#fdf0e1` | `#c77700`, 1.2, gestrichelt `5,4` | Ersetzt, ruhend, Risiko, offen |
| `neutral` | `#ffffff` | `#d2d2d7`, 1.2 | Beteiligter ohne Besitzaussage, erzeugte Datei |

Typ-Tag (kleines Kästchen oben links) und Eyebrow-Text in der Strichfarbe der Box. Pfeile: `muted` Standard, `accent` für den Hauptweg (zählt zum Fokus-Budget), `link` für externe Aufrufe, gestrichelt `4,3` für optional/asynchron/Rückweg.

Mapping auf die Type-Referenzen: `focal` = `hub-strong`, `backend` = `hub`, `store` = `neutral`, `external` = `ext`, `input` = `neutral`, `optional` = `dorm`, `security` = `dorm`. Wo eine Referenz `coral` sagt, ist `accent` gemeint.

## Typografie

Nur IBM Plex. Keine Serifen.

```html
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:ital,wght@0,400;0,500;0,600;1,400&family=IBM+Plex+Mono:wght@400;500;600&display=swap" rel="stylesheet">
```

| Rolle | Schrift | Größe | Gewicht |
|---|---|---|---|
| `{title}` H1 der Seite | IBM Plex Sans | 1.6–2rem | 600 |
| `{node-name}` | IBM Plex Sans | 12–13px | 600 |
| `{sublabel}` | IBM Plex Mono | 9–10px | 400 |
| `{eyebrow}` Zonen, Tags | IBM Plex Mono | 7–8px, Versalien, `letter-spacing 0.14em` | 500 |
| `{arrow-label}` | IBM Plex Mono | 8px, Versalien, `letter-spacing 0.08em` | 500 |
| `{callout}` Anmerkung | IBM Plex Sans kursiv | 13–14px | 400 |

SVG-Attribute: `font-family="'IBM Plex Sans', system-ui, sans-serif"` bzw. `"'IBM Plex Mono', ui-monospace, monospace"`. Mono nur für Technisches (Pfade, Befehle, Versionen, Labels an Pfeilen), Namen immer in Sans.

## Kontrast

`muted #6e6e73` auf `paper #fffff8` liegt bei etwa 5:1 und reicht für Text ab 8px. Text auf Besitzerfarben immer `ink`, nie die Strichfarbe (Ausnahme: Tag und Eyebrow).
