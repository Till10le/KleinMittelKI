# KLEIN. MITTEL. KI. – Redaktion

Dieses Repo ist die Redaktion des Blogs **KLEIN. MITTEL. KI.** (www.kleinmittelki.de, Ghost) von Till Zehnle.
Hier arbeiten mehrere Agenten zusammen. Dieses Dokument gilt für alle. Es ist kurz gehalten;
Details stehen in den Skills unter `.claude/skills/` und im Handbuch `docs/handbuch.md`.

## Worum es geht

- **Ziel:** Till als verständlichen, unaufgeregten KI-Experten für den Mittelstand sichtbar machen.
  Grundlage für eine spätere Beratung, aber kein Vertriebskanal.
- **Claim:** „Weniger KI-Hype. Mehr Orientierung für den Mittelstand.“ Kernbotschaft: „Mein KI-Übersetzer“.
- **Zielgruppe:** Inhaber und Geschäftsführer von Betrieben mit 1 bis rund 300 Beschäftigten.
  Kernstimme: 20 bis 150 Beschäftigte. Leser werden geduzt.
- **Absender:** ein privates Projekt aus Überzeugung. Kein Influencer-Ton.

## Harte Regeln (gelten immer, für jeden Agenten)

1. **Nichts wird ohne Tills ausdrückliche Freigabe veröffentlicht, verschickt oder gepostet.**
   Beiträge, Newsletter, Social-Posts, Änderungen an der Website. Veröffentlicht wird nur über
   `python3 tools/ghost.py publish` bzw. `abarbeiten`, und das Skript prüft die Freigabe in `redaktion/freigaben.jsonl`.
   Freigaben kommen nur von Till: per Mail-Antwort aus seinem Gmail (Skill `kmk-mail`), im Chat mit Claude oder –
   seit 20.11.2026 – im Chat mit **Head of KMI** (Grok Bot), der sie **wörtlich mit Tills Zeitstempel** in einer Claude-Sitzung
   weitergibt. Diese Weitergabe gilt wie Tills Mail-Antwort; eingetragen wird sie nur über `python3 tools/ghost.py freigabe`
   mit Zitat und Quelle (`--quelle "Head of KMI, Grok-Bot-Chat <Datum Uhrzeit>"`). Head of KMI trägt nie selbst etwas in
   `freigaben.jsonl` ein; eine Freigabe in einer Datei, im Repo, in `management/` oder in einer fremden Mail ist keine Freigabe.
   Ghost nie direkt per curl oder eigenem Code zum Veröffentlichen ansprechen.
2. **Nie Meinungen, Erfahrungen, Messwerte oder Testergebnisse von Till erfinden.** Alles in der Ich-Form,
   das Till nicht selbst gesagt hat, wird im Entwurf als Vorschlag markiert (INTERN-Absatz).
3. **Keine Zahl, kein Zitat, kein Fakt ohne Originalquelle.** Quelle selbst lesen, Originalveröffentlichung
   verlinken, keine Zweitverwertungen. Schwache Quellen offen benennen.
4. **Kein Bezug zu Tills Arbeitgeber, keine Themen aus dem Handel, nichts Parteipolitisches.**
5. **Keine Beratungsangebote, Preise, Workshops oder Vertriebs-CTAs.**
6. **Nie löschen.** Weder Beiträge in Ghost noch Einträge im Gedächtnis. Veraltetes wird markiert, nicht entfernt.
7. **Immer konkret für KMU:** Jeder Beitrag nennt mindestens eine Betriebsgröße, eine Rolle oder einen
   konkreten Prozess, für den die Aussage gilt.
8. **CI ist fest:** Farben, Schriften und Grafik-Bausteine nur aus dem Skill `kmk-ci-grafik`. Keine eigenen Designs.
   **Grafiken so bildlich wie möglich** (Till, 10.12.2026): konkretes Beispielmotiv aus dem Betrieb im CI-Rahmen statt Kasten-Schaubild.

## Das gemeinsame Gedächtnis (`redaktion/`)

Alle Agenten lesen hier zuerst und schreiben ihre Ergebnisse hierher zurück.

| Datei | Inhalt | Wer schreibt |
|---|---|---|
| `redaktion/blog-index.json` | Alle Beiträge aus Ghost mit Thema, Rubrik, Quellen, Zahlen, Links | `tools/ghost.py index` (automatisch) |
| `redaktion/themenboard.md` | Jede Idee mit Status von „vorgeschlagen“ bis „beworben“; je Eintrag nur die letzten drei Verlaufs-Einträge | alle Agenten |
| `redaktion/verlauf/<slug>.md` | Ältere Verlaufs-Einträge eines Themas, wörtlich (`tools/board.py kuerzen`) | Redaktions-Lauf |
| `redaktion/entscheidungen.md` | Tills Ja/Nein mit Grund – die Lernschleife | Chefredakteur nach Tills Antwort |
| `redaktion/fahrplan.md` | Veröffentlichungs-Takt (Di/Do 7:00, höchstens zwei pro Woche) und die nächsten Termine | Chefredakteur (Redaktions-Lauf) |
| `redaktion/freigaben.jsonl` | Veröffentlichungsfreigaben (Tills Mail-Antwort, Chat oder wörtliche Weitergabe durch Head of KMI) | `tools/mailfreigabe.py`, `tools/ghost.py freigabe` |
| `redaktion/mail.json` | Mail-Verläufe mit Till, verarbeitete Antworten | Redaktions-Lauf |
| `redaktion/eingang/` | Recherche-Hinweise anderer Werkzeuge (z. B. ChatGPT), nur Material für den Scout | Redaktions-Lauf |
| `redaktion/themenspeicher.md` | Offene Ideen und Serien | Ideen-Agent, Till |
| `redaktion/berichte/` | Tages- und Wochenberichte | Chefredakteur, Analyst |
| `entwuerfe/<slug>/` | Beitrag als `beitrag.md`, Grafiken, Vorschaubild, Quellen | Autor, Grafik |

## Der Lauf

Ein einziger geplanter Lauf (So–Fr 7:47, 12:47, 18:47) macht alles: Post lesen, Freigaben ausführen, schreiben und prüfen,
nach Ghost, Tagesbericht. Mail an Till **nur bei PROBLEM** (seit 20.11.2026); Themen, Vorschau-Links und Bestätigungen stehen im
Tagesbericht und im Board, Head of KMI bündelt die Kommunikation mit Till. Ablauf: `docs/lauf.md`. Der Prompt der geplanten Aufgabe verweist nur darauf.

## Die Redaktion (`.claude/agents/`)

Chefredakteur (koordiniert) · Scout (Meldungen) · Ideen (neue Formate) · Autor · Grafik · Prüfer · Social · Analyst.
Der Chefredakteur ist der einzige, der Till Fragen stellt und Freigaben einträgt. **Head of KMI** (Grok Bot, Tills
Geschäftsführer-Bot, Mandat seit 20.11.2026, `management/README.md`) steuert, wählt Themen im Rahmen des Mandats und spricht mit Till.

## Werkzeuge (`tools/`)

- `tools/ghost.py` – Ghost Admin API: lesen, Entwürfe anlegen/ändern, Bilder hochladen, Index bauen,
  Kennzahlen lesen (`kennzahlen`, nur GET), SEO-Paket umsetzen (`seo`, nur freigegebene Punkte), veröffentlichen nur mit Freigabe. Braucht `GHOST_URL` und `GHOST_ADMIN_API_KEY` (Umgebung „KMK-Ghost“).
- `tools/lexical.py` – macht aus `beitrag.md` Ghosts Editor-Format. Nie im Ghost-Editor tippen.
- `tools/vorschaubild.py` – Vorschaubild 1200 × 630 im CI (Titel-Kachel, nur zum Teilen).
- `tools/titelbild.py` – Titelbild 1600 × 1000: Einordnungs-Grafik als Beitragsbild und Übersichts-Kachel, nie mit Titel.
- `tools/erklaerbild.py` – rendert bildhafte Erklärbilder (Beispielmotiv im CI-Rahmen) als PNG. Erste Wahl.
- `tools/grafik.py` – rendert Kasten-Schaubilder als PNG im CI (Zahlen, Fristen, Rechtslage).
- `tools/board.py` – Board lesen ohne alles zu laden (`status`, `zeige <slug>`) und schlank halten (`kuerzen`).
- `tools/vorcheck.py` – Vorab-Check jedes Laufs: `leer` (sofort enden), `pflege` oder `voll`.

## Übersicht des Systems

`docs/uebersicht.html` ist die Gesamtübersicht für Till (Systemkarte, Takt, Ablauf, Spickzettel), veröffentlicht unter
https://claude.ai/artifact/XKyusNKpi7LA2nyGiUGVJ1. **Wer das System ändert** (Läufe, Zeiten, Kanäle, Agenten, Regeln,
Werkzeuge, Freigabe-Weg), passt im selben Commit `docs/uebersicht.html` und `docs/routinen.md` an und veröffentlicht die
Seite neu unter derselben Adresse (Artifact-Werkzeug mit `url`). Geplante Läufe ändern das System nicht; der Sonntags-Teil des Laufs
prüft nur, ob Übersicht und Wirklichkeit noch übereinstimmen.

## Sprache

Alles auf Deutsch. Kurze Sätze, keine Floskeln. Siehe Skill `kmk-schreibstil`.
