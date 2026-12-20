# Prüfung – Newsletter #12 (Di 22.12.2026, 7:05)

Datum: 20.12.2026 (Lauf So 7:47, Sonntags-Teil), Prüfer, Fassung 1
Geprüft: `beitrag.md`; Originalquellen am 20.12. selbst geladen und gelesen (Bitkom-PM „Erstmals nutzt die Mehrheit der
Unternehmen KI“ vom 14.09.2026 inkl. Methodik; OpenAI „Now everyone can put data to work“ vom 10.09.2026; KfW Fokus
Volkswirtschaft Nr. 558 vom 15.09.2026, PDF, inkl. Kasten „Untersuchungsmethodik“); die drei verlinkten Blogbeiträge in Ghost;
`redaktion/blog-index.json` (Stand 16.12.2026); versendeter Text aller Ausgaben #1–#11 in Ghost (`ghost.py get`, nur lesen);
Live-Abruf aller Links; `python3 tools/lexical.py`.

## Ergebnis: BESTANDEN

Eine kleine Präzisierung direkt korrigiert (siehe unten). Keine offenen Mängel.

## Direkt korrigiert

- Zahlenblock, Satz 2: „Das sind 7,6 Tsd. Euro Umsatz je Vollzeitbeschäftigten.“ → „Das sind 7,6 Tsd. Euro **mehr** Umsatz je
  Vollzeitbeschäftigten.“ (KfW S. 1/4: „um 7,6 Tsd. EUR … höhere Arbeitsproduktivität“; ohne „mehr“ las es sich als absoluter Wert.)

## Checkliste

1. Fakten: ok. Bitkom: 603 Unternehmen ab 20 Beschäftigten, telefonisch, KW 28–33 2026 (= „im Sommer“), 57 % / vor zwei
   Jahren 20 %, 28 % „wenig“, 59 % „überhaupt nicht“ nach eigener Einschätzung – wörtlich so. OpenAI: Data agent in ChatGPT Work,
   10.09.2026, Fragen in normaler Sprache, interaktive Dashboards – so. KfW Nr. 558: 3,4 % / 7,6 Tsd. EUR je
   Vollzeitäquivalent, Werte 2024, typisches mittelständisches Unternehmen, rund 5.500 Unternehmensantworten (Produktivität),
   Produktivität = Jahresumsatz je Vollzeitäquivalent, Kausalität offen, Rendite-Zusammenhang „rund knapp einem Fünftel“ der
   KI-Nutzer mit hoher Rendite – so. Kopfzeile „KfW Research · September 2026“ stimmt.
2. Grundgesamtheit/Grenzen: ok (ab 20 Beschäftigten, Selbsteinschätzung, Betriebe unter 20 fehlen; KfW: Panel, 2024,
   typisches Unternehmen, Umsatz statt Gewinn, Zusammenhang statt Beweis).
3. Originalquelle: ok. KfW-PDF direkt verlinkt (HTTP 200, application/pdf). Bitkom und OpenAI stecken in den verlinkten
   Blogbeiträgen (wie in #8/#9 üblich).
4. Nichts erfunden: ok. Ich-Satz in 01 ist sinngemäß aus Tills Bitkom-Beitrag („… nicht an der Technologie, sondern an der
   Übersetzung in den eigenen Arbeitsalltag“; im Newsletter „Technik“, ohne „gerade“ – zulässige Glättung). Ich-Satz in 03
   beschreibt nur den vorhandenen Beitrag. Szenen (Agentur 25, Büro 30), Einstieg, Zahlenblock-Text und Gedanke im
   INTERN-Absatz als VORGESCHLAGEN markiert.
5. Platzhalter: ok, keine.
6. Format: ok. Titel 46 Zeichen, Form `#12: …`; Teaser 125 Zeichen, Aufzählung, ungleich Titel; zwei Alternativen im INTERN;
   Nummer #12 = #11 + 1. Abschnitte 01–04, „Aus dem Archiv“ wie in #8/#9; Gedanke 32 Wörter; Button korrekt; Trennlinie;
   Schluss wörtlich, dann „Bis bald“ / „Till“.
7. Kategorie leer, Tag `#newsletter`: ok.
8. Für-KMU-Zeile: entfällt (Newsletter).
9. Ton/Verbote: ok. „Hallo,“, keine Floskeln/Hype/Gefühlswörter, kein Rhythmus-Versprechen, kein CTA, kein Handel, kein
   Arbeitgeber. („Beratungs-“ kommt nur im INTERN-Absatz vor.)
10. KMU-Bezug je Abschnitt: ok. 01 Agentur mit 25 Leuten / ab 20 Beschäftigten; 02 Büro mit 30 Beschäftigten, Buchhaltung,
    Angebotsliste; 03 mittelständische Unternehmen, Vorgang Angebot; 04 eigener Vorgang, Zeit messen.
11.–12a. Grafik/Vorschaubild/Titelbild: entfällt (Newsletter, Zahlenblock wörtlich nach Vorlage `kmk-newsletter`).
13. Ghost-Vorschau: noch nicht angelegt, nicht geprüft.
14. Wie bisher: ok. Aufbau entspricht #8/#9 (Archiv-Ausgaben) und Vorlage.

Wiederholung: Weder die drei Beiträge noch Bitkom-57 %, Data Agent oder KfW 3,4 % kommen in #1–#11 vor (Bitkom-Treffer in #8
ist die andere Studie zur KI-Suche). Bookmark-Titel und -Teaser wörtlich aus dem Index, alle drei Beiträge `published`, live
HTTP 200, ebenso https://www.kleinmittelki.de/. `tools/lexical.py` läuft (24 Knoten, 4 Zwischenüberschriften).

## Hinweise (kein Mangel, Tills Entscheidung)

- Titel mit zwei Doppelpunkten („#12: Zum Jahresende: …“) liest sich etwas holprig; Alternative B im INTERN vermeidet das.
- Zahlenblock: „nur für knapp ein Fünftel“ – KfW schreibt „von einer Ausnahme abgesehen“ (2-%-Quantil). Vereinfachung vertretbar.
