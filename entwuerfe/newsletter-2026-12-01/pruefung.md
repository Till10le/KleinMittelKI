# Prüfung – Newsletter #9 (Di 01.12.2026, 7:05)

Datum: 29.11.2026 (Sonntags-Lauf), Prüfer, Fassung 1
Geprüft: `beitrag.md`, `quellen.md`, Originalquellen selbst geladen und gelesen (Destatis PM 408, IW-Studie),
`redaktion/blog-index.json` (Stand 29.11.2026 06:51), `redaktion/referenz/` (#1–#8, Schatten-KI-Beitrag),
frühere `newsletter-*`-Ordner, `python3 tools/lexical.py`.

## Ergebnis: NICHT BESTANDEN

Ein Mangel (ein Halbsatz ohne Quelle). Sonst alles ok. Nach der Korrektur ist keine neue Prüfung der übrigen Punkte nötig,
nur ein Blick auf den geänderten Satz.

## Mängel

1. **Zahlenblock, „Genau gelesen“, Satz 2: „viele Handwerksbetriebe fehlen also“ steht nicht in der Quelle.**
   Destatis PM 408 sagt nur „Unternehmen … mit mindestens 10 Beschäftigten“; über Handwerk steht dort nichts, und
   `quellen.md` belegt die Aussage auch nicht anderweitig. Die Schlussfolgerung ist plausibel, aber ein Fakt ohne
   Quelle (CLAUDE.md Regel 3). Außerdem zählt Destatis Unternehmen, nicht Betriebe.
   Korrekturvorschlag: „Unternehmen mit weniger als 10 Beschäftigten zählen nicht mit, Kleinstbetriebe fehlen also ganz.“
   (Oder den Handwerks-Halbsatz mit einer gelesenen Quelle zur Betriebsgröße im Handwerk belegen.)

## Checkliste

1. Fakten: ok bis auf Mangel 1. Destatis PM 408 vom 24.11.2026 am 29.11. selbst geladen (HTTP 200): 33 % kleine
   Unternehmen 10–49, 49 % mittlere 50–249, 73 % große, „kleine Unternehmen: +10 Prozentpunkte“, häufigste Technologie
   „Erzeugung von Bildern, Videos, Ton und Audio (59 %)“, jährliche IKT-Erhebung – alles wörtlich so. Kopfzeile
   „Destatis · November 2026“ stimmt. IW-Studie (Engels/Hammermann) selbst geladen: 33,5 % unter 50 vs. 25,5 % ab 250,
   44,5 % vs. 21,3 % bei Förderung, „Reine Verbote würden vor allem engagierte Beschäftigte treffen …“, n = 2.793
   KI-Nutzer – Abschnitt 01 gibt das ohne Prozentwerte korrekt als Vergleich wieder.
2. Grundgesamtheit/Grenzen: ok (ab 10 Beschäftigten, Unternehmensbefragung, keine Aussage zu Tiefe/Nutzen; im
   Archiv-Abschnitt „KI-Nutzende“, „Zusammenhang, keine Ursache“).
3. Originalquelle verlinkt: ok (destatis.de PM, Link erreichbar). Bookmark auf eigenen Beitrag erreichbar (HTTP 200).
4. Nichts erfunden: ok. Keine Ich-Sätze. Alle Vorschläge (Einstieg, 01, Zahlenblock-Text, Gedanke) im INTERN-Absatz.
5. Platzhalter: ok, keine.
6. Format: ok. Titel 36 Zeichen, Form `#9: …`; Teaser 113 Zeichen, Aufzählung, ungleich Titel; Gedanke 32 Wörter;
   zwei Alternativen für Titel/Teaser im INTERN-Absatz; Nummer #9 = #8 + 1 (Index).
7. Kategorie leer, Tag `#newsletter`: ok. Kein Titelbild nötig (ghost.py nimmt Newsletter aus).
8. Für-KMU-Zeile: entfällt (Newsletter).
9. Ton/Verbote: ok. „Hallo,“, keine Floskeln, kein Hype, kein Rhythmus-Versprechen, kein CTA, kein Handel/Arbeitgeber.
   Schluss wörtlich nach Vorlage, dann „Bis bald“ / „Till“; Button korrekt.
10. KMU-Bezug: ok (Betriebe unter 50 Beschäftigten, 10–49, Kundenangebot, Teamrunde).
11. Darstellung: ok. Zahlenblock wörtlich nach Vorlage (Farben, Maße), darunter „Quelle: …“ mit Link und Datum wie in #8.
    Bookmark-Karte: Titel und Teaser wörtlich wie im Blog-Index, Herausgeber „KLEIN. MITTEL. KI.“.
12./12a. Vorschaubild/Titelbild: entfällt (Newsletter).
13. Ghost-Vorschau: noch nicht in Ghost, entfällt.
14. Wie bisher: ok. Aufbau entspricht #7 (ein Beitrag + Zahl + Gedanke). „Aus dem Archiv“ als Überschrift hat Till in #8
    selbst verwendet; Begründung (kein neuer Beitrag seit #8) steht im INTERN-Absatz.
    Wiederholung: Schatten-KI-Beitrag in #1–#8 nicht verlinkt (#1 trug nur den Slug, Inhalt KI-Bilder – geprüft);
    „33“, Destatis und IW kommen in keiner früheren Ausgabe vor (#1–#8 in `referenz/` durchsucht). Zahlen aus #8
    (PwC, Bitkom 50 %, 11,4 %) nicht wiederholt.
    `python3 tools/lexical.py` läuft ohne Fehler (18 Knoten, Überschriften 01–03 korrekt).

## Hinweise (nicht blockierend)

- „Frag in der nächsten Teamrunde …“ stand schon im Gedanken von #4 und #7 und steht hier zweimal (Einstieg und Gedanke).
  Vorschlag für den Gedanken: „Ob dein Betrieb in der Statistik als KI-Nutzer zählt, sagt wenig. Schreib auf, wer bei euch
  welches KI-Werkzeug wofür nutzt. Daraus wird deine erste ehrliche Bestandsaufnahme.“
- „was Beschäftigte auf eigene Faust nutzen, taucht darin womöglich nicht auf“ ist eine Vermutung, durch „womöglich“
  gekennzeichnet und im INTERN-Absatz als Vorschlag genannt – vertretbar.
- Überschneidung mit Board-Thema `destatis-ki-nutzung-2026` / `status-quo-dezember-2026` ist im INTERN-Absatz offen
  benannt, samt Alternative (IW-Zahl). Entscheidung liegt bei Till.
- Keine Tippfehler gefunden; nichts direkt geändert.

---

## Runde 2 – 29.11.2026: BESTANDEN

- Mangel 1 behoben: Im Zahlenblock steht jetzt „Unternehmen mit weniger als 10 Beschäftigten zählen nicht mit,
  Kleinstbetriebe fehlen also ganz.“ Das deckt sich mit Destatis PM 408 („mit mindestens 10 Beschäftigten“).
  Im Entwurf kommt „Handwerk“ nicht mehr vor. Der übrige Text des Blocks ist unverändert.
- `python3 tools/lexical.py` läuft ohne Fehler (18 Knoten, Überschriften 01–03 unverändert).
- Damit sind alle Punkte der Checkliste ok. Die Hinweise aus Runde 1 (Teamrunde-Formel) bleiben bestehen, blockieren aber nicht.
