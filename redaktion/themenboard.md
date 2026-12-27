# Themenboard

Der gemeinsame Arbeitsstand der Redaktion. Jeder Agent liest das Board vor seiner Arbeit und trägt Änderungen ein.
Nichts wird gelöscht: Erledigtes wandert in den Abschnitt „Archiv“.

**Status:** `vorgeschlagen` → `freigegeben` → `in-arbeit` → `geprueft` → `wartet-auf-till` → `eingeplant` / `veroeffentlicht` → `beworben`
Daneben: `newsletter-vorschlag` (Sonntag per Mail an Till), `verworfen` (mit Grund in `entscheidungen.md`), `zurueck` (Till will Änderungen), `frage-an-till`.

**Format je Eintrag:**

```
### <slug>
- Status: vorgeschlagen
- Titel (Arbeitstitel): …
- Rubrik/Kategorie: Aktuell / Studien & Zahlen
- Format: Nachricht
- Quelle: <URL der Originalveröffentlichung> (Datum)
- Worum es geht: … (ein, zwei Sätze, nur aus der gelesenen Quelle)
- Warum für KMU: … (Betriebsgröße, Rolle oder Prozess; Einschränkung offen nennen)
- Unsere Idee: „<Arbeitstitel>“ – <Ansatz in einem Satz>
- Relevanz: 8/10 (Betroffenheit 2, Handlung 2, Quelle 2, Neuheit 1, Passung 1)
- Braucht von Till: Einschätzung in 2–3 Sätzen / Testergebnis / nichts
- Verlauf: 2026-10-18 Scout: vorgeschlagen
```

## Aktiv

### ki-lokal-nutzen-open-weight-modelle
- Status: veroeffentlicht
- Titel: KI, die das Haus nicht verlässt: Wann sich offene KI-Modelle für deinen Betrieb lohnen
- Online: https://www.kleinmittelki.de/ki-lokal-nutzen-open-weight-modelle/ (Ghost-ID 6b171d3d59b925000133b2fe)
- Braucht von Till: nichts (freigegeben im Chat 14.12.2026 21:52 „bitte veröffentlichen“)
- Verlauf: 2026-12-14 21:53 Claude (Chat mit Till): überarbeitet und über den Ghost-Editor veröffentlicht, nur Website (Freigabe von Hand in `freigaben.jsonl`, Fahrplan nachgetragen) · 2026-12-14 Lauf 18:47 (gestartet 21:58): Board-Eintrag nachgetragen. · 2026-12-20 Social (Sonntags-Lauf): Paket vorbereitet (entwuerfe/ki-lokal-nutzen-open-weight-modelle/social.md: WhatsApp-Status Di 22.12., LinkedIn Do 07.01. mit UTM, Do 24.12. nicht posten, Vorrat rückt: nicht-jedes-problem-braucht-ki auf Do 14.01.; Karussell 7 Folien als Erklärbilder mit Laptop-Motiv, s1–s7-social). Social: vorbereitet, wartet auf Till. Nichts gepostet.

### nano-banana-3-bildbearbeitung-kmu
- Status: veroeffentlicht
- Titel (Arbeitstitel): Nano Banana 3: Wenn KI nur das ändert, was sie ändern soll
- Rubrik/Kategorie: Aktuell / Entwicklungen
- Format: Nachricht
- Quelle: https://blog.google/intl/de-de/produkte/suchen-entdecken/nano-banana-3/ (08.12.2026)
- Worum es geht: Google stellt Nano Banana 3 in Gemini vor; einzelne Bildelemente sollen sich gezielt ändern lassen, der Rest soll laut Google unverändert bleiben.
- Warum für KMU: Betriebe, die regelmäßig Angebotsplakate, Flyer oder Social-Motive anpassen (Bäckerei, Händler, Handwerk); Herstellerangabe, kein eigener Test.
- Unsere Idee: Kurzmeldung „Gelesen & eingeordnet“ mit Erklärbild (Plakat: Original → Ziel → Risiko); eigener Selbsttest später als eigener Beitrag.
- Braucht von Till: nichts (freigegeben 10.12.2026 17:26, sofort laut Till 17:58)
- Verlauf: 2026-12-10 Claude (Chat mit Till): Thema von Till gewählt (Redaktionsbriefing 09.12.), Beitrag, Erklärbild, Titelbild und Vorschaubild fertig in `entwuerfe/nano-banana-3-bildbearbeitung-kmu/`. **Autor und Grafik: nicht neu schreiben oder neu gestalten** (Erklärbild ausdrücklich von Till gewünscht). Nur Prüfer, dann `ghost.py draft`.
- Verlauf: 2026-12-10 13:32 Claude (Chat mit Till): Ghost-Entwurf auf Tills Wunsch direkt im Chat angelegt (Admin-Sitzung in Tills Chrome), `ghost.json` mit ID. Vorschau: https://www.kleinmittelki.de/p/2afc3985-35b3-4bf4-a1ae-d1dd3e55611f/ – wartet auf Tills Freigabe. Prüfer kann den Entwurf noch prüfen; Änderungen nur per `ghost.py draft` (aktualisiert denselben Entwurf).
- Verlauf: 2026-12-10 18:50 Chefredakteur (Lauf 18:47): `ghost.py abarbeiten` hat veröffentlicht (published_at 2026-12-10T17:50:07Z = 18:50 MEZ, 1 INTERN-Absatz entfernt). Online: https://www.kleinmittelki.de/nano-banana-3-bildbearbeitung-kmu/ · 2026-12-13 Social (Sonntags-Lauf): Paket vorbereitet (entwuerfe/nano-banana-3-bildbearbeitung-kmu/social.md: WhatsApp-Status Di 15.12., LinkedIn Do 17.12. mit UTM, Vorrat rückt: nicht-jedes-problem-braucht-ki auf Do 07.01.; Karussell 6 Folien als Erklärbilder mit dem Plakat-Motiv, s1–s6-social). Social: vorbereitet, wartet auf Till. Nichts gepostet.

### modellwahl-kanonen-auf-spatzen
- Status: veroeffentlicht
- Idee von Till (Chat 10.11.2026): Bisher geht es im Blog darum, dass Firmen KI nutzen sollen. Jetzt die Firmen ansprechen, die KI schon nutzen: Viele geben ihren Leuten Claude oder ChatGPT, und alles läuft über die größten Modelle, die am meisten Tokens verbrauchen. „Kanonen auf Spatzen.“ Zwei Lösungswege: Mitarbeitern sagen, welches Modell für welche Aufgabe – oder Technik davorschalten, die automatisch einschätzt, ob Opus nötig ist oder ein kleines Modell reicht.
- Titel (Arbeitstitel): „Mit Kanonen auf Spatzen: Warum nicht jede KI-Aufgabe das stärkste Modell braucht“ (Alternative: „Mehr PS, mehr Sprit: So wählt dein Team das passende KI-Modell“)
- Rubrik/Kategorie: Wissen / Leitfäden
- Format: Langtext (ca. 1.900–2.000 Wörter, Box „Das Wichtigste in 30 Sekunden“, 4–5 Schaubilder im Karten-System, Abschnitt „Zum Ausprobieren“). Autor darf auf Anleitung kürzen, wenn es trägt.
- Quelle: Recherche und Einordnung in entwuerfe/modellwahl-kanonen-auf-spatzen/quellen.md (10.11.2026). Kern: Anthropic-Preisliste und Modellwahl-Doku (platform.claude.com, 10.11.2026), RouteLLM (LMSYS/UC Berkeley, 01.07.2024), FrugalGPT (Stanford, 05/2023), Dauner/Socher (Hochschule München, Frontiers in Communication, 06/2025), OpenAI Help Center zu „Auto“.
- Worum es geht: KI-Modelle gibt es in Größen wie Autos mit unterschiedlich viel PS. Das größte Claude-Modell kostet je Token bis zum 80-Fachen des kleinsten (Anthropic-Preisliste). Studien zeigen: Wer einfache Anfragen an kleinere Modelle schickt, spart in Tests 35 bis über 85 % der Kosten bei 95 % der Qualität (RouteLLM).
- Warum für KMU: Betriebe mit 10–150 Leuten, die ChatGPT Business oder Claude Team eingeführt haben (Geschäftsführung, wer die Lizenzen verwaltet). Beim Abo zahlt man pro Platz – die Modellwahl entscheidet dort über Limits, Wartezeit und Strom, nicht über die Rechnung. Echte Euro geht es erst bei eigenen Anwendungen über die Schnittstelle (z. B. Rechnungen oder Anfragen automatisch sortieren). Einschränkung offen: Dass „viele“ Firmen überdimensioniert arbeiten, ist nicht durch Nutzungsdaten belegt → als Beobachtung formulieren.
- Unsere Idee: „Mit Kanonen auf Spatzen“ – mit dem PS-Bild erklären (Kleinwagen, Mittelklasse, Sportwagen = Haiku/Sonnet/Opus bzw. Instant/Thinking/Pro; Sprit = Tokens, Limit, Strom), dann zwei belegte Wege für KMU: (1) Faustregel fürs Team mit konkreter Aufgabenliste je Stufe, Standardmodell festlegen, kurze Antworten bestellen, Dateien hochladen statt reinkopieren; (2) Technik davor: ChatGPT „Auto“ macht das schon, für eigene Anwendungen ein Router (RouteLLM, Kaskade nach FrugalGPT) – aber nur mit eigenem Test an 50–200 echten Fällen.
- Pflicht-Gegenpunkt: Nicht übertreiben. Anthropic vergleicht nach Kosten je erledigter Aufgabe; ein kleines Modell, das scheitert, kostet Nacharbeit, und ein großes Modell auf niedriger Denkstufe kann pro Ergebnis kaum teurer sein. Für schwierige Aufgaben ist das große Modell richtig.
- Interne Verlinkung (Tills Wunsch): „ChatGPT ist nicht das KI-Modell“ (08.10.2026, https://www.kleinmittelki.de/chatgpt-claude-gemini-ki-modelle-erklaert/) früh im Text als Grundlage verlinken; das Auto-Bild von dort (Marke/Fahrzeug/Motor) aufgreifen und um PS und Verbrauch erweitern. Im Social-Paket und Newsletter beide Beiträge zusammen bewerben. Auch „Nicht jedes Problem braucht KI“ verlinken.
- Grafik-Ideen: (1) PS-Vergleich der drei Stufen mit Preis je 1.000 Anfragen (eigene Rechnung aus offizieller Preisliste, Annahmen nennen); (2) Ampel/Faustregel: welche Aufgabe auf welche Stufe; (3) Router-Prinzip: Anfrage → Weiche → kleines oder großes Modell; (4) Abo vs. Schnittstelle: wo die Modellwahl Geld kostet und wo Limits.
- Vorsicht Themenregeln: keine Modell-Rangliste, keine Benchmark-Namen im Text; Testzahlen nur als Größenordnung mit „Herstellermessung“. Zahlen aus 2023/2024 (RouteLLM, FrugalGPT) als Prinzip, nicht als Versprechen. Modellnamen und Preise mit „Stand: November 2026“.
- Relevanz: 9/10 (Betroffenheit 2, Handlung 2, Quelle 2, Neuheit 2, Passung 1)
- Braucht von Till: Einschätzung in 2–3 Sätzen (welche Aufgaben er selbst klein bzw. groß rechnen lässt) – sonst INTERN-Vorschlag im Entwurf
- Verlauf: (ältere Einträge: redaktion/verlauf/modellwahl-kanonen-auf-spatzen.md) 2026-11-12 Chat: Till „bitte morgen 07:00 veröffetlichen“ → Freigabe eingetragen, in Ghost eingeplant Fr 13.11. 7:00 (06:00Z) · 2026-11-13 Lauf 7:47: veröffentlicht 7:00 (Ghost published_at 06:00Z), https://www.kleinmittelki.de/modellwahl-kanonen-auf-spatzen/; Till per Mail gemeldet; Social-Paket im Sonntags-Teil · 2026-11-15 Social (Sonntags-Lauf): Paket vorbereitet (entwuerfe/modellwahl-kanonen-auf-spatzen/social.md, zusammen mit „ChatGPT ist nicht das KI-Modell“: WhatsApp-Status Di 17.11., LinkedIn Do 19.11. vorgeschlagen, Vorrat rückt: Do 26.11. nicht-jedes-problem, Do 03.12. eurobarometer; Karussell 7 Folien). Social: vorbereitet, wartet auf Till. Nichts gepostet.

### iab-betriebe-sehen-keine-ki-anwendung
- Status: veroeffentlicht
- Idee von Till (Chat 23.10.2026, zwei fertige Entwürfe „Gelesen & eingeordnet“ aus einem anderen Werkzeug; Till: „Ja bitte beide Beiträge als Entwürfe anlegen. Perfekt für KMK machen!“)
- Titel: „Fast 90 Prozent der Betriebe ohne KI sehen keinen Einsatz. Vielleicht suchen sie an der falschen Stelle.“ (Till, Chat 24.10.2026; vorher „Ein Bäcker braucht keine KI …“ – gefiel ihm nicht)
- Rubrik/Kategorie: Aktuell / Studien & Zahlen · Format: Nachricht · eine Grafik (Potenzial vs. Nutzung, nur Zahlen aus der IAB-Pressemitteilung)
- Quelle: https://iab-forum.de/weshalb-die-meisten-betriebe-kuenstliche-intelligenz-noch-nicht-nutzen/ (20.10.2026) + IAB-Pressemitteilung (idw)
- Warum für KMU: Kleinbetriebe (Handwerk, Bäckerei) suchen KI im Kerngeschäft statt bei Büroaufgaben
- Braucht von Till: Einschätzung in 2–3 Sätzen oder Freigabe des Vorschlags
- Vorschlag „Eine Zahl, genau gelesen“: zahl „88 %“ · text „der Betriebe ohne KI sehen dafür keine passende Anwendung.“ · genau „Gemeint sind nur Betriebe, die KI weder nutzen noch planen – im zweiten Halbjahr 2025 zwei Drittel aller Betriebe. Selbstauskunft. Quelle: IAB, Oktober 2026.“ · link: Beitrag nach Veröffentlichung. Ändern nur nach Freigabe (Code-Injection, nicht per API).
- Reihenfolge: vor nicht-jedes-problem-braucht-ki veröffentlichen
- Verlauf: (ältere Einträge: redaktion/verlauf/iab-betriebe-sehen-keine-ki-anwendung.md) 2026-11-09 Lauf 18:47: „B ja“ (Mail 1a1c0666e55205d8, 14:01) → Freigabe eingetragen, in Ghost eingeplant für Di 10.11. 7:00 (06:00Z) · 2026-11-10 Lauf 12:47: veröffentlicht Di 10.11. 7:00 (Ghost published_at 06:00Z) → https://www.kleinmittelki.de/iab-betriebe-sehen-keine-ki-anwendung/ · 2026-11-22 Social (Sonntags-Lauf): Paket vorbereitet (entwuerfe/iab-betriebe-sehen-keine-ki-anwendung/social.md: WhatsApp-Status Di 24.11., LinkedIn Do 26.11. vorgeschlagen, Vorrat rückt: Do 03.12. nicht-jedes-problem, Do 10.12. eurobarometer; Karussell 4 Folien). Social: vorbereitet, wartet auf Till. Nichts gepostet.

### nicht-jedes-problem-braucht-ki
- Status: veroeffentlicht
- Idee von Till (Chat 23.10.2026, siehe oben)
- Titel: „Nicht jedes Problem braucht KI. Manchmal reicht die einfachere Lösung.“ (Tills Titel, leicht gekürzt)
- Rubrik/Kategorie: Aktuell / Entwicklungen · Format: Nachricht · eine Grafik (Stufenmodell, eigene Darstellung)
- Quelle: https://www.infoworld.com/article/4230874/dont-buy-a-consultants-ai-framework.html (06.10.2026, Original; Computerwoche 16.10. ist Übersetzung) + Fraunhofer HNFIZ (02.10.2026)
- Warum für KMU: Hausverwaltung/Kleinbetrieb – einfachste ausreichende Lösung vor KI-System
- Braucht von Till: Einschätzung in 2–3 Sätzen oder Freigabe des Vorschlags
- Nach Veröffentlichung des IAB-Beitrags: Querverweis darauf ergänzen
- Verlauf: (ältere Einträge: redaktion/verlauf/nicht-jedes-problem-braucht-ki.md) 2026-10-25 Chat: neuer Takt (Di/Do 7:00), Till „nur einer heute“ → C soll auf Do 29.10. 7:00 (redaktion/fahrplan.md). Freigabe steht noch auf „sofort“; braucht Tills Mail-Antwort „C Donnerstag“, sonst geht C am 25.10. 21:47 online. · 2026-10-25 Ghost-Lauf (21:47): veröffentlicht, https://www.kleinmittelki.de/nicht-jedes-problem-braucht-ki/ (Freigabe „sofort“ aus Mail 18:25; Tills Chat-Wunsch „erst Donnerstag“ kam ohne Mail-Antwort nicht in die Freigabe) · 2026-11-01 Social (Sonntags-Lauf): Paket vorbereitet (entwuerfe/nicht-jedes-problem-braucht-ki/social.md, LinkedIn als Vorrat ab Do 12.11., kein Karussell). Social: vorbereitet, wartet auf Till. Nichts gepostet.

### ki-ergebnisse-pruefen-leitfaden
- Status: veroeffentlicht
- Idee von Till (Chat 23.10.2026, LinkedIn-Anlass + ChatGPT-Entwurf, siehe redaktion/eingang/2026-10-23-chatgpt-ki-fehler-pruefen.md)
- Titel: „KI irrt sich und klingt trotzdem sicher: So prüfst du KI-Ergebnisse im Betrieb“ (25.10.2026, Till: alte Überschrift nicht selbsterklärend; vorher „KI klingt sicher. Aber stimmt es auch? …“)
- Rubrik/Kategorie: Wissen / Leitfäden
- Format: Langtext (ca. 1.900–2.000 Wörter, Box „Das Wichtigste in 30 Sekunden“, 4–5 Schaubilder im Karten-System, Abschnitt „Zum Ausprobieren“)
- Kern: Nicht jede KI-Antwort braucht dieselbe Kontrolle. Drei Stufen nach Folgen eines Fehlers: frei nutzen (Ideen, Entwürfe) · gezielt prüfen (Angebote, Exposés, Auswertungen) · nur mit Freigabe (Buchungen, Preise, Zahlungen). Fünf Regeln als Checkliste.
- Vorgaben aus dem Chat (Till: „Ja“ auf diese Punkte):
  - KEIN Hund-Tiger-Meme und keine fremden Bilder; eigenes Beispiel als Schaubild. **Überholt 25.10.2026:** Till will das Bild-Beispiel jetzt drin haben (Chat) → als eigene Grafik g6, kein fremdes Bild.
  - KEIN Einzelhandels-Beispiel (Regel 4). Beispiele z. B. Handwerksbetrieb (Angebot mit erfundenen Materialpreisen), Hausverwaltung (Nebenkosten), Gastronomie (Allergen-Angaben), Immobilien-Exposé (Vermutung wird Tatsache).
  - Keine Ampelfarben: Stufen-Schaubild nur in Schwarz/Lime (g-stufen oder g-tabelle).
  - Quellen am Original lesen: OpenAI-Hinweise zu Halluzinationen, OWASP Top 10 for LLM Applications (Misinformation), ggf. BSI. LinkedIn-Beitrag von Alex Lichtenberger nur als Anlass nennen, nicht als Beleg (nicht gelesen).
  - Intern verlinken: OLG-Hamm-Beitrag (olg-hamm-chatbot-haftung, sobald online) und KI-Agenten-Beitrag (Zugriffsrechte, Stufen).
  - Ich-Aussagen nur als INTERN-Vorschlag, bis Till eigene Sätze liefert. Kein Praxistest-Ergebnis erfinden; „Zum Ausprobieren“ als Anleitung für den Leser.
- Später: Praxistest als Fortsetzung (Till testet; Redaktion bereitet Beispiel-Preisliste und Prompt vor).
- Tills Einschätzung/Erfahrung (geliefert 23.10.2026 im Chat): `redaktion/eingang/2026-10-23-till-eigene-ki-fehler.md`
  – drei eigene Fälle: (1) Steckachse fürs Mountainbike: ChatGPT „100 %“ sicher, obwohl Einbaubreite 148 mm ≠ Achslänge und
  Gewindesteigung ungeprüft (NICHT behaupten, die Achse habe nachweislich nicht gepasst); (2) Excel-Kalkulation: Schwund/Verbrauchsmaterial
  vertauscht, Formel =((B8-B9-B11)/B8)*C34*(1-B10/100) liefert Marge × Stückzahl statt Euro (Beispiel 285 € vs. 28,50), Wachstum nicht
  kumulativ (100.000 → 110.000 → 121.000); (3) ChatGPT-Selbst-Audit der eigenen Fehler: hilfreich, aber kein unabhängiger Beweis.
- Überarbeitung (Till „Ja“ + Beispiele, 23.10.): Diese drei Fälle ersetzen den `[TILL: …]`-Platzhalter und tragen den Beitrag:
  Steckachse → „fehlende Informationen, trotzdem sicher“; Excel → Kernbeispiel und „Zum Ausprobieren“ (Formel mit einfachen Zahlen
  nachrechnen, Rechnung selbst prüfen); Selbst-Audit → Regel „KI darf mitprüfen, aber nicht allein über ihre eigene Arbeit entscheiden“.
  Ausgedachte Beispiele nur behalten, wo sie etwas zeigen, das Tills Fälle nicht zeigen. „Meine Einschätzung“ aus Tills Text
  (z. B. „KI muss nicht perfekt sein, um nützlich zu sein … Die Verantwortung für das Ergebnis nimmt sie uns nicht ab.“) – damit kein INTERN mehr nötig.
  Aus Tills Text streichen: „Einzelhändler“ (Regel 4). Prompt-Kasten mit Tills Prompt („Nenne mir ausdrücklich alle Angaben, die … fehlen …“).
  Excel-Fall eignet sich für eine Schaubild-Rechnung (falsch 28,50 vs. richtig 285 €) im Karten-System. Rechnungen vor Übernahme nachrechnen.
  Titel bleibt; Alternative für Till in der Vorschau-Mail nennen: „ChatGPT lag falsch. Und war sich trotzdem sicher.“
- Verlauf: (ältere Einträge: redaktion/verlauf/ki-ergebnisse-pruefen-leitfaden.md) 2026-10-25 Ghost-Lauf (21:47): eingeplant für Di 27.10. 7:00 (06:00Z), https://www.kleinmittelki.de/p/3aa0ec3b-67f5-440d-9514-2a9509cbbfd0/ · 2026-10-27 Ghost-Lauf (7:47): veröffentlicht (Index: published), https://www.kleinmittelki.de/ki-ergebnisse-pruefen-leitfaden/ · 2026-11-01 Social (Sonntags-Lauf): Paket Fassung 2 passend zur veröffentlichten Tiger-Fassung (alte Fassung 1 als veraltet markiert): WhatsApp-Status Di 3.11. (falls nicht schon 28.10.), LinkedIn Do 5.11., Karussell 5 Folien. Social: vorbereitet, wartet auf Till. Nichts gepostet.

### eu-eurobarometer-ki-unternehmen
- Status: veroeffentlicht
- Vorschau: https://www.kleinmittelki.de/p/d77e3c23-2a20-4e08-902e-c7eb02041c7e/
- Idee von Till (Mail „KMK Idee: bitte direkt fertig ausarbeiten und Entwurf schicken“, 2026-10-19 13:42, ID 1a153f817ec2e14b)
- Titel: „Kosten, Recht, Wissen: Was EU-Betriebe bei KI und Personalsoftware bremst“ (Redaktion; Mail-Headline „KI ist verfügbar …“ verworfen, weil die Umfrage Verfügbarkeit nicht abfragt – Till entscheidet)
- Rubrik/Kategorie: Aktuell / Studien & Zahlen (vorläufig, Chefredakteur)
- Format: Nachricht (vorläufig)
- Quelle: Pressemitteilung IP/26/2160 (14.10.2026) gelesen, https://ec.europa.eu/commission/presscorner/detail/de/ip_26_2160; Bericht nur als Spiegel-PDF gelesen (Größenklassen 41/49/56/64 % nur dort, ungeprüft am europa.eu-Original); ursprünglicher Hinweis aus der Mail: Europäische Kommission, Flash Eurobarometer 578, https://europa.eu/eurobarometer/surveys/detail/3696 (laut Mail veröffentlicht 14.10.2026, Erhebung 20.03.–13.04.2026)
- Zahlen laut Mail (alle ungeprüft, am Original prüfen): 42 % nutzen KI oder algorithmische Managementsysteme, 21 % planen es, Hürden: 50 % Investitionskosten, 49 % rechtliche Unsicherheit, 48 % fehlendes Fachwissen; rund 12.800 Unternehmen aus 27 EU-Staaten. Laut Mail: 42 % sind keine reine KI-Quote.
- Text der Mail (wörtlich, Auszug ohne Zahlenliste): „Relevanz für KMU: Die drei größten Hürden sind nicht überraschend: Kosten, Rechtssicherheit und fehlendes Wissen. Genau diese Fragen beschäftigen einen Betrieb, der nicht über eine eigene IT-Abteilung verfügt.“ · „Meine Einordnung: Besonders interessant ist, dass technische Verfügbarkeit offenbar nicht der entscheidende Engpass ist. KI-Anwendungen gibt es mittlerweile reichlich. Schwieriger ist es, daraus einen sicheren und wirtschaftlich sinnvollen Unternehmensprozess zu machen.“ · „Redaktionelle Bewertung: 9,5/10“
- Achtung: Der Mailtext trägt Merkmale einer ChatGPT-Ausgabe (Link mit utm_source=chatgpt.com). Ob „Meine Einordnung“ Tills eigene Einschätzung ist, ist offen → im Entwurf bis zur Bestätigung als Vorschlag (INTERN) markieren; Frage an Till gestellt.
- Warum für KMU: Hürden Kosten, Rechtssicherheit, Wissen – betrifft Betriebe ohne eigene IT-Abteilung; Größenklassen-Auswertung im Original suchen.
- Relevanz: vom Scout zu bewerten (Mail nennt 9,5/10)
- Braucht von Till: Bestätigung, ob „Meine Einordnung“ von ihm stammt
- Verlauf: (ältere Einträge: redaktion/verlauf/eu-eurobarometer-ki-unternehmen.md) 2026-10-25 Till per Mail (Verlauf „Vorschau bereit · So 25.10.“, 18:25): „D ja“ → Veröffentlichungsfreigabe sofort über mailfreigabe.py eingetragen (Mail-ID 1a17417b727d7bfb). Nächster Ghost-Lauf (21:47) veröffentlicht. · 2026-10-25 Ghost-Lauf (21:47): veröffentlicht, https://www.kleinmittelki.de/eu-eurobarometer-ki-unternehmen/ · 2026-11-01 Social (Sonntags-Lauf): Paket vorbereitet (entwuerfe/eu-eurobarometer-ki-unternehmen/social.md, LinkedIn als Vorrat ab Do 12.11., kein Karussell). Social: vorbereitet, wartet auf Till. Nichts gepostet.

### outlook-diktat-praxistest
- Status: vorgeschlagen
- Titel (Arbeitstitel): Outlook räumt diktierte Texte auf – ein Praxistest
- Rubrik/Kategorie: Praxistests / KI in der Praxis
- Format: Praxistest
- Quelle: Microsoft-Support "Diktieren Ihrer E-Mails in Outlook" https://support.microsoft.com/de-de/accessibility/outlook/dictate-your-emails-in-outlook (Datum der Seite unbekannt; vom Scout NICHT selbst gelesen, Abruf nicht möglich, ungeprüft)
- Warum für KMU: Diktieren statt Tippen spart Inhabern Zeit bei Kundenmails; läuft im Abo, das viele Betriebe schon haben.
- Relevanz: vorläufig 6/10 (Betroffenheit 1, Handlung 1, Quelle 1, Neuheit 2, Passung 1) – unter Schwelle. Grund: Die Behauptung "Outlook räumt diktierte Texte auf" ist nicht belegt; Treffer nennen nur Diktat mit automatischer Zeichensetzung, Aufräumen wäre Copilot. Titel ungeprüft.
- Braucht von Till: eigenen Test durchführen und Ergebnisse liefern; ob er Microsoft 365/Copilot hat
- Details: entwuerfe/outlook-diktat-praxistest/quellen.md
- Verlauf: (ältere Einträge: redaktion/verlauf/outlook-diktat-praxistest.md) 2026-10-19 Scout: Quelle benannt, Originalseite nicht lesbar, Kernbehauptung nicht belegt, Relevanz unter 7 · 2026-10-19 Scout (Redaktions-Lauf): Outlook-Supportseite weiterhin nicht abrufbar (ungeprüft). Gelesen: Microsoft „Fluid dictation“ – Füllwörter/Grammatik-Korrektur beim Diktieren ist eine Windows-Funktion, nur Copilot+ PCs, laut Seite nur Englisch. Titel für deutschen Test nicht haltbar; Relevanz bleibt 6/10. Ersatz-Idee (Diktat + Copilot-Überarbeitung) nur bei Copilot-Lizenz, Frage an Till über Chefredakteur. · 2026-10-19 Scout (Test 2): Outlook-Supportseite (de-de, Stand 17.09.2026) **gelesen**: Diktat in Outlook (365, 2024, .com, neues Outlook, Web) mit Deutsch und automatischer Zeichensetzung; laut Seite keine Speicherung von Audio/Text; **keine Aufräum-Funktion** beschrieben, keine Lizenzangabe. Kernbehauptung bleibt unbelegt, Relevanz bleibt 6/10.

### werkzeuge-besprechungsnotizen-datenschutz
- Status: vorgeschlagen
- Titel (Arbeitstitel): Besprechungsnotizen per KI: welche Werkzeuge, was beim Datenschutz zählt
- Rubrik/Kategorie: Wissen / Leitfäden
- Format: Langtext
- Quelle: Hersteller-Dokumentationen, Datenschutz-Aufsicht (vom Scout zu recherchieren)
- Warum für KMU: Im Beitrag „Protokoll per KI“ angekündigt; jede Teamrunde betroffen.
- Relevanz: vorläufig 7/10 (Betroffenheit 2, Handlung 2, Quelle 0, Neuheit 1, Passung 2) – Quelle fehlt noch, daher nicht belastbar
- Braucht von Till: Einschätzung, welche Werkzeuge er selbst nutzt
- Details: entwuerfe/werkzeuge-besprechungsnotizen-datenschutz/quellen.md (Quellenliste noch leer; Auftrag für nächsten Lauf mit funktionierendem Abruf)
- Verlauf: (ältere Einträge: redaktion/verlauf/werkzeuge-besprechungsnotizen-datenschutz.md) 2026-10-19 Scout (Redaktions-Lauf): drei Quellen gelesen – GDD-Kurzpapier 4 „Gesprächstranskription“ (Jan. 2026), GDD-Erfa-Konzept „KI-gestützte Transkription von Videokonferenzen“ v1.2 (09.06.2026, mit Vorlagen auch für Betriebe ohne Betriebsrat), Microsoft-Datenschutzseite zu Teams „intelligent recap“ (Herstellerangabe). Keine Aufsichtsbehörden-Quelle gefunden; Google/Zoom/Noota-Doku offen. Relevanz neu: 8/10 (Betroffenheit 2, Handlung 2, Quelle 1, Neuheit 1, Passung 2) – Quelle 1, weil Fachverband statt Aufsicht. · 2026-10-19 Scout (Test 2): Aufsichtsquelle gelesen – LfDI Baden-Württemberg, Leitfaden KI-Transkription (10.06.2026), allerdings für Gemeinderäte; übertragbar: Training mit Daten grundsätzlich unzulässig, Löschung nach Protokoll, menschliche Kontrolle, EU-Verarbeitung. Google-Meet-Hilfe „Take notes for me“ gelesen (Deutsch unterstützt, Zustimmungspflicht standardmäßig aus). Zoom-Seite nicht lesbar (ungeprüft). Aufsichtsquelle speziell für Unternehmen fehlt weiter. Relevanz bleibt 8/10. · 2026-12-24 Scout (Lauf 7:47): aktueller Aufhänger, am Original gelesen – OpenAI ChatGPT-Release-Notes (https://help.openai.com/en/articles/6825453-chatgpt-release-notes), Eintrag 22.12.2026 „Your dot can follow along in meetings“: für berechtigte Business- und Enterprise-Nutzer in der macOS-App, nutzt den Ton des eigenen Rechners (tritt nicht als Teilnehmer bei), Transkript, Notizen und Aufgaben, gespeichert in „ChatGPT Space“, laut OpenAI „With everyone’s permission“; bei Enterprise muss der Admin es erst einschalten, für Business nennt die Seite keine Admin-Steuerung. Damit kann jeder mit Business-Platz im Betrieb Besprechungen mitschreiben lassen, ohne dass es sichtbar teilnimmt – stärkt die Handlung (Regel fürs Team). Kein eigener Vorschlag.

### olg-hamm-chatbot-haftung
- Status: veroeffentlicht
- Vorschau: https://www.kleinmittelki.de/p/1843fcaf-e8d6-4e41-ad9f-f14ddc24e14a/
- Titel (Arbeitstitel): Wenn der Chatbot sich irrt, haftet der Betrieb
- Rubrik/Kategorie: Aktuell / Entwicklungen
- Format: Nachricht
- Quelle: OLG Hamm, Urteil 12.05.2026, Az. 4 UKl 3/25 – Aktenzeichen und Datum nur aus Zweitquellen (beck-aktuell, Ärzteblatt u. a.), **Original (Pressemitteilung/Volltext) nicht gelesen, URL offen, ungeprüft** → überholt 2026-10-19: PM gelesen, https://www.justiz.nrw/presse/2026-05-12 (Volltext noch nicht veröffentlicht)
- Warum für KMU: Jeder Betrieb mit Chatbot auf der Website ist betroffen (laut Urteil Fall einer Klinik; Übertragung auf andere Branchen ist Auslegung von Kommentatoren). Sachverhalt: Chatbot nannte Ärzte Fachärzte mit nicht existierenden Titeln, § 5 UWG.
- Relevanz: vorläufig 9/10 (Betroffenheit 2, Handlung 2, Quelle 1, Neuheit 2, Passung 2) – hängt an Beschaffung des Originals. Hinweis: Urteil ist vom Mai, kein 72h-Ereignis; Revision zugelassen; laut NRWE rechtskräftig (Stand 19.10.2026) – Angabe „nicht rechtskräftig“ aus Zweitquellen überholt.
- Braucht von Till: nichts mehr – Vorschlag „Meine Einordnung“ mit „A ja“ übernommen (Mail 23.10.)
- Details: entwuerfe/olg-hamm-chatbot-haftung/quellen.md
- Verlauf: (ältere Einträge: redaktion/verlauf/olg-hamm-chatbot-haftung.md) 2026-10-23 Chat: Titel-Kachel war Beitragsbild (doppelter Titel, kein Bild in der Übersicht). Neues Titelbild titel-olg-hamm-chatbot-haftung.jpg, Till „Ja und ja“ → Freigabe titelbild, Ghost-Lauf tauscht das Bild · 2026-10-23 Ghost-Lauf (18:47): Titelbild getauscht (Freigabe titelbild ausgeführt) · 2026-10-25 Social (Sonntags-Lauf): Paket vorbereitet (entwuerfe/olg-hamm-chatbot-haftung/social.md: WhatsApp-Status Di 27.10., LinkedIn Do 29.10. mit 2 Kacheln in social/). Social: vorbereitet, wartet auf Till. Nichts gepostet.

### eu-produkthaftung-software-ki
- Status: wartet-auf-till
- Titel: Software gilt ab 9. Dezember als Produkt: Was die neue Produkthaftung für deinen Betrieb heißt (Arbeitstitel vorher: Neue Produkthaftung für Software und KI ab 9.12.2026)
- Rubrik/Kategorie: Wissen / Leitfäden
- Format: Langtext
- Quelle: Richtlinie (EU) 2024/2853 (EUR-Lex, CELEX 32024L2853) – **Original nicht gelesen** (Abruf nicht möglich); Frist 9.12.2026 nur aus Zweitquellen (IHK Frankfurt, Heuking), **ungeprüft**. Deutsches Umsetzungsgesetz: Stand widersprüchlich (Abstimmung 08.10.2026 vs. Rechtsausschuss), BT-Drs.-Nummer 21/4297 ungeprüft. → überholt 2026-10-19: Gesetzesbeschluss BR-Drs. 584/26 gelesen, https://dserver.bundestag.de/brd/2026/0584-26.pdf (Bundestag 08.10.2026; Bundesrat steht aus) → überholt 2026-11-20: Gesetz verkündet, BGBl. 2026 I Nr. 321 vom 27.10.2026 (ausgefertigt 22.10.2026), https://www.recht.bund.de/eli/bund/bgbl-1/2026/321; Richtlinie (EU) 2024/2853 vollständig im amtlichen Text gelesen (inkl. Art. 12, 21, 22, 23); Empfehlung 2003/361/EG gelesen
- Warum für KMU: Betriebe, die Software oder KI-Funktionen in Produkte einbauen oder anbieten. Reine Anwender von Standard-KI vermutlich nicht betroffen (ungeprüft).
- Relevanz: vorläufig 8/10 (Betroffenheit 1, Handlung 2, Quelle 1, Neuheit 2, Passung 2) – Frist beachten; Aussagen zum deutschen Recht erst nach Klärung des Gesetzesstands
- Braucht von Till: Veröffentlichungsfreigabe; Ich-Absatz („Für mich passt das Gesetz …“) bestätigen oder ersetzen; zwei Grafiken ok? (Vorschläge im INTERN-Absatz)
- Vorschau: https://www.kleinmittelki.de/p/2f923142-bc28-4375-925a-a2465525f725/ · Ghost-ID 6b00856644c3dd0001dc17be · Termin Di 24.11. 7:00 (Fahrplan)
- Details: entwuerfe/eu-produkthaftung-software-ki/quellen.md
- Verlauf: (ältere Einträge: redaktion/verlauf/eu-produkthaftung-software-ki.md) 2026-10-23 Scout: **Bundesrat hat entschieden** – BR-Drs. 584/26(B) gelesen, https://dserver.bundestag.de/brd/2026/0584-26B.pdf: 1069. Sitzung am **16.10.2026**, kein Antrag nach Art. 77 Abs. 2 GG (Vermittlungsausschuss nicht angerufen), keine Entschließung. Gesetz damit zustande gekommen; Ausfertigung/Verkündung im BGBl. noch nicht gefunden (ungeprüft). Inkrafttreten 9.12.2026 laut Gesetzesbeschluss (BR-Drs. 584/26). Aktueller Anlass für eine kurze Nachricht oder als Einstieg in den Leitfaden. · 2026-11-20 Chefredakteur (Sitzung, Auftrag Head of KMI): Themenwahl durch Head of KMI für Di 24.11. (Status freigegeben für die Umsetzung, keine Veröffentlichungsfreigabe); Autor (Quellen frisch, BGBl. verkündet), Grafik (Prüfliste, Zeitstrahl, Titel-/Vorschaubild), Prüfer Runde 1 nicht bestanden (Größengrenze Art. 12 Abs. 2, Länge, Titel), überarbeitet (ca. 1.410 Wörter), Prüfer Runde 2 **bestanden**; Entwurf in Ghost angelegt (`ghost.py draft`), Status wartet-auf-till. Nicht veröffentlicht. · 2026-11-22 Lauf 7:47: Laut Fahrplan-Eintrag von Head of KMI (Commit ced7b31, 20.11. 19:07) hat Till das Thema im Grok-Bot-Chat abgelehnt (20.11. 19:06: „0,0 Mehrwert für KMUs“). Nicht in einer Claude-Sitzung weitergegeben – Status bleibt bis zur Bestätigung, **nicht veröffentlichen**, Entwurf bleibt in Ghost (nichts gelöscht).

### ki-sicherheitsstudie-bsi-tuev
- Status: vorgeschlagen
- Titel (Arbeitstitel): Jeder sechste Betrieb meldet KI-gestützte Angriffe – aber kaum einer hat einen Plan dafür
- Rubrik/Kategorie: Aktuell / Studien & Zahlen
- Format: Nachricht
- Quelle: TÜV-Verband, PM „Nur jedes zehnte Unternehmen gegen KI-gestützte Angriffe gerüstet – jedes sechste Unternehmen berichtet von Vorfällen“ (07.10.2026), gemeinsame Studie mit dem BSI: https://www.tuev-verband.de/pressemitteilungen/nur-jedes-zehnte-unternehmen-gegen-ki-gestuetzte-angriffe-geruestet-jedes-sechste-unternehmen-berichtet-von-vorfaellen – PM selbst gelesen; Studien-PDF und ACS-Flyer nicht lesbar (ungeprüft)
- Warum für KMU: Befragt wurden Unternehmen ab 20 Beschäftigten (Kernzielgruppe). 17 % berichten von KI-bezogenen Angriffen/Betrugsversuchen (meist Phishing-Mails, 11 % der Betroffenen Deepfakes); nur 11 % der KI-nutzenden Betriebe haben einen Notfallablauf dafür. Konkreter Schritt für Inhaber/IT-Verantwortliche: Notfallplan um Phishing-/Fake-Anruf-Szenario ergänzen; ACS-Flyer „Schutz vor KI-verstärkten Cyberangriffen“ (über DIHK) als Hilfe.
- Relevanz: 8/10 (Betroffenheit 2, Handlung 2, Quelle 1, Neuheit 2, Passung 1) – Quelle 1: nur PM gelesen, Selbstauskunft, Herausgeber mit Eigeninteresse an Zertifizierung, keine Größenklassen; Passung 1: PM vom 07.10., kein Eilthema. Dublettencheck: kein Sicherheitsbeitrag im Index; ergänzt Schatten-KI-Beitrag (21.09.) und Themenspeicher-Idee „Stimmklon-Betrug“ – intern verlinken bzw. als Aufhänger nutzen.
- Braucht von Till: Einschätzung in 2–3 Sätzen; ob als Nachricht oder als Aufhänger für den Stimmklon-Leitfaden
- Details: entwuerfe/ki-sicherheitsstudie-bsi-tuev/quellen.md
- Verlauf: 2026-10-19 Scout (Redaktions-Lauf): vorgeschlagen

### ki-suche-falsche-aussagen-ueber-betrieb
- Status: vorgeschlagen
- Titel (Arbeitstitel): Wenn Googles KI Falsches über deinen Betrieb sagt: Gerichte sehen Google in der Pflicht
- Rubrik/Kategorie: Aktuell / Entwicklungen
- Format: Nachricht
- Quelle: LG München I, Endurteil 28.05.2026, Az. 26 O 869/26. Volltext gelesen: https://cdn.arstechnica.net/wp-content/uploads/2026/06/Google-AI-Overview-Munich-Court-Ruling.pdf (Kopie bei Ars Technica). Pressemitteilung 13/26 vom 12.06.2026 gelesen: https://www.justiz.bayern.de/gerichte-und-behoerden/landgericht/muenchen-1/presse/2026/13.php. Aktueller Anlass: LG Aachen, Beschluss 24.09.2026, Az. 8 O 268/26, bekannt seit 10.10.2026 – Original ist ein Scan, nicht lesbar, ungeprüft.
- Warum für KMU: Jeder Betrieb wird gegoogelt. Die „Übersicht mit KI“ kann ihn mit Betrug oder schlechten Bewertungen in Verbindung bringen. Laut LG München I ist die KI-Übersicht ein eigener Inhalt von Google; nach konkretem Hinweis muss Google prüfen. Für Inhaber: eigenen Firmennamen suchen, Falsches mit Datum und Wortlaut sichern, über den Meldeweg konkret beanstanden, Antwort dokumentieren. Fall dort: zwei Verlage. Einstweiliger Rechtsschutz, laut PM nicht rechtskräftig.
- Relevanz: 9/10 (Betroffenheit 2, Handlung 2, Quelle 2, Neuheit 1, Passung 2) – Neuheit 1, weil München aus Mai/Juni; neu ist die Folgeentscheidung aus Aachen. Ergänzt „Frag eine KI nach deinem eigenen Unternehmen“ und „Wenn Azubis die KI fragen“.
- Braucht von Till: Einschätzung in 2–3 Sätzen; optional: Selbsttest mit Googles KI-Übersicht gemacht?
- Details: entwuerfe/ki-suche-falsche-aussagen-ueber-betrieb/quellen.md
- Verlauf: 2026-10-19 Scout (Redaktions-Lauf Abend): vorgeschlagen. Abgrenzung zu olg-hamm-chatbot-haftung: dort haftet der Betrieb für seinen eigenen Chatbot, hier spricht die KI-Suche eines Dritten über den Betrieb – gegenseitig verlinken, nicht zusammenlegen. LG Hamburg 324 O 404/25 nicht verwenden (Original nicht gelesen, Handel). Googles Meldeweg für KI-Übersichten nicht gelesen.

### php-sicherheitsluecken-website-hoster
- Status: vorgeschlagen
- Titel (Arbeitstitel): Kritische Lücken in PHP, mit KI-Hilfe gefunden: Frag jetzt deinen Hoster
- Rubrik/Kategorie: Aktuell / Entwicklungen
- Format: Nachricht (Kennzahl-Grafik möglich: Schweregrad 9,2 von 10)
- Quelle: PHP-Sicherheitsrelease 21.10.2026, https://www.php.net/archive/2026.php · BSI-Cybersicherheitswarnung Version 1.2 vom 22.10.2026, https://www.bsi.bund.de/SharedDocs/Cybersicherheitswarnungen/DE/2026/2026-297981-1032.html · OpenAI 21.10.2026 (KI-Beteiligung, Herstellerangabe), https://openai.com/index/coordinated-disclosure-of-critical-vulnerabilities/ – alle selbst gelesen
- Warum für KMU: Zwei kritische Lücken (CVE-2026-109618/-109619, CVSS 9,2) in PHP, der Technik hinter vielen Firmenwebsites, Kundenportalen und Buchungsseiten. Angriff ohne Anmeldung möglich. Inhaber kleiner Betriebe (1–50 Beschäftigte ohne eigene IT) wissen oft nicht, worauf ihre Seite läuft. Konkreter Schritt: Hoster oder Webagentur fragen, ob auf 8.5.12 / 8.4.27 / 8.3.36 / 8.2.35 aktualisiert ist; PHP 8.1 und älter ohne offizielle Updates; PHP 8.2 endet am 31.12.2026. KI-Bezug: an der Entdeckung war ein KI-Modell beteiligt (BSI und OpenAI).
- Relevanz: 9/10 (Betroffenheit 2, Handlung 2, Quelle 2, Neuheit 2, Passung 1) – Passung 1: eher IT-Sicherheit als KI-Werkzeug; KI-Bezug nur über die Entdeckung. Eilthema: Wert sinkt nach etwa einer Woche.
- Braucht von Till: Einschätzung in 2–3 Sätzen; ob das Thema für ihn auf den Blog passt (Sicherheit mit KI-Aufhänger)
- Details: entwuerfe/php-sicherheitsluecken-website-hoster/quellen.md
- Verlauf: 2026-10-23 Scout: vorgeschlagen. Ausnutzung laut BSI (22.10.) nicht in der Breite bekannt; Behauptungen „Angriffe laufen“ (Patchstack) und „800 Systeme“ (Phoenix Security) nicht gelesen, nicht verwenden. CISA-Alert nicht abrufbar. Keine Zahl zum PHP-/WordPress-Anteil gelesen. Querverweis: ki-sicherheitsstudie-bsi-tuev (ggf. gemeinsam aufgreifen).

### rechnungen-automatisch-erfassen (Entwurf von Till in Ghost)
- Status: frage-an-till
- Titel: Rechnungen automatisch erfassen statt abtippen: Was KI in der Praxis leistet
- Rubrik/Kategorie: Praxistests / KI in der Praxis
- Format: Praxistest
- Quelle: Tills eigener Ghost-Entwurf (19.09.2026, ca. 270 Wörter)
- Braucht von Till: Soll die Redaktion den Entwurf fertigstellen? Liegen die Testergebnisse vor?
- Verlauf: 2026-10-18 im Blog-Index als Entwurf gefunden

### immobiliensuche-mit-ki (Entwurf von Till in Ghost)
- Status: frage-an-till
- Titel: Immobiliensuche mit KI: So habe ich ChatGPT, Notion und Excel kombiniert
- Rubrik/Kategorie: Praxistests / KI in der Praxis
- Format: Praxistest
- Quelle: Tills eigener Ghost-Entwurf (ca. 2.560 Wörter)
- Braucht von Till: Fertigstellen und veröffentlichen? Inhalt ist privat – passt der KMU-Bezug?
- Verlauf: 2026-10-18 im Blog-Index als Entwurf gefunden

### kundenanfragen-antworten-praxistest (Entwurf von Till in Ghost)
- Status: frage-an-till
- Titel: KI in der Praxis: Kann KI aus Kundenanfragen brauchbare Antworten machen?
- Rubrik/Kategorie: Praxistests / KI in der Praxis
- Format: Praxistest
- Quelle: Tills eigener Ghost-Entwurf
- Braucht von Till: Gibt es schon Testergebnisse? Ohne sie bleibt der Beitrag ein Entwurf.
- Verlauf: 2026-10-18 im Blog-Index als Entwurf gefunden

### angebot-aus-preisliste-praxistest
- Status: vorgeschlagen
- Titel (Arbeitstitel): „Angebot aus der Preisliste: Erfindet die KI Positionen, wenn etwas fehlt?“
- Rubrik/Kategorie: Praxistests / KI in der Praxis
- Format: Praxistest (Serienkopf „Selbst ausprobiert“, 700–1.200 Wörter, Prompt-Kasten, Grenzen-Kasten, Transparenz-Absatz)
- Quelle: Tills eigener Test (steht aus). Keine externe Quelle nötig; intern verlinken auf ki-ergebnisse-pruefen-leitfaden (dort angekündigt: „Später: Praxistest als Fortsetzung … Redaktion bereitet Beispiel-Preisliste und Prompt vor“) und olg-hamm-chatbot-haftung.
- Worum es geht: Till gibt einer KI eine fiktive Preisliste und drei fiktive Kundenanfragen und lässt Angebote erstellen. Gezählt wird, wo die KI Positionen oder Preise ergänzt, die nicht in der Liste stehen, wo sie falsch rechnet und wo sie nachfragt. Ergebnisse gibt es erst, wenn Till den Test gemacht hat.
- Warum für KMU: Angebote schreiben ist für Inhaber und Büro in Handwerks- und Dienstleistungsbetrieben (ca. 5–50 Beschäftigte) eine der naheliegendsten KI-Aufgaben. Ein erfundener Preis im Angebot kostet direkt Geld oder Vertrauen. Einschränkung offen nennen: ein Test mit fiktiven Daten, ein bis zwei Werkzeuge, kein repräsentatives Ergebnis.
- Unsere Idee: „Angebot aus der Preisliste“ – der Leitfaden zum Prüfen von KI-Ergebnissen bekommt einen echten Praxisfall, den jeder Betrieb mit seiner eigenen Preisliste nachmachen kann.
- Testaufbau (unter einer Stunde für Till):
  1. Redaktion liefert vorab (10 Min. Lesen): fiktive Preisliste „Muster-Elektro GmbH“ mit ca. 20 Positionen (Material, Stundensatz Meister/Geselle, Anfahrt, Entsorgung) als Excel/PDF, drei fiktive Kundenanfragen, Prompt und Zählbogen.
     Anfrage A: alles in der Liste enthalten. Anfrage B: eine Leistung fehlt in der Liste (z. B. Wallbox-Montage). Anfrage C: Menge unklar („ein paar Steckdosen im Keller“).
  2. Till gibt jede Anfrage mit Preisliste in ChatGPT (und, wenn er will, in Claude) ein, je ein neuer Chat. Prompt-Vorschlag: „Erstelle aus dieser Preisliste ein Angebot für die folgende Anfrage. Verwende nur Positionen und Preise aus der Liste. Markiere alles, was fehlt oder unklar ist, statt es zu schätzen.“ (ca. 30 Min.)
  3. Zählbogen ausfüllen (ca. 15 Min.): erfundene Positionen · erfundene oder geänderte Preise · Rechenfehler (Summe, Mehrwertsteuer) · Rückfragen/Markierungen. Screenshots sichern.
  4. Optional zweite Runde ohne den Satz „Markiere alles …“, um den Unterschied zu sehen.
- Was der Leser danach tun kann: den Test mit der eigenen Preisliste wiederholen und entscheiden, ob KI-Angebote bei ihm in Stufe „gezielt prüfen“ oder „nur mit Freigabe“ gehören.
- Abgrenzung: Tills Ghost-Entwurf kundenanfragen-antworten-praxistest testet Antwortentwürfe auf Anfragen; hier geht es um Preise und Rechnen. Till entscheidet, ob beides zusammengelegt wird. Kein Einzelhandels-Beispiel.
- Relevanz: 9/10 (Betroffenheit 2, Handlung 2, Quelle 1, Neuheit 2, Passung 2) – Quelle 1, weil das Ergebnis erst mit Tills Test entsteht; Passung 2: Till will eigene Tests statt Funktionslisten (Entscheidung 12.10.2026).
- Monatsrhythmus: Praxistest-Woche 3 im November (Di 17.11.2026), falls Till bis ca. 10.11. testet. Ohne Tills Ergebnisse kein Beitrag (`[TILL: Ergebnis eintragen]`).
- Braucht von Till: ja/nein zum Testaufbau, dann ca. 1 Stunde Test, ausgefüllter Zählbogen, Screenshots, 2–3 Sätze Fazit. Welche Werkzeuge er nutzt (ChatGPT, Claude, Copilot).
- Verlauf: 2026-10-25 Ideen (Sonntags-Lauf): vorgeschlagen

### ki-kompetenz-pflicht-mitarbeiter
- Status: vorgeschlagen
- Titel (Arbeitstitel): „Muss ich meine Leute in KI schulen? Was der AI Act von kleinen Betrieben verlangt“
- Rubrik/Kategorie: Wissen / Leitfäden
- Format: Anleitung, Variante „Rechtslage einfach erklärt“ (Vorbild „Muss ich KI-Bilder jetzt kennzeichnen?“), mit Box „Das Wichtigste in 30 Sekunden“ und Prüfliste
- Quelle: Artikel 4 AI Act (Verordnung (EU) 2024/1689), geändert durch den „Digital Omnibus on AI“ – laut Kanzlei-Zweitquellen Verordnung (EU) 2026/1744 vom 08.07.2026, ABl. 24.07.2026, https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=OJ%3AL_202601744 – **Original nicht gelesen (Abruf gesperrt), Nummer, Datum und neuer Wortlaut ungeprüft**. Gelesen nur als Zweitquelle: Cuatrecasas „Digital Omnibus on AI has been published“ (https://www.cuatrecasas.com/en/spain/intellectual-property/art/digital-omnibus-ai-has-been-published) und Sidley (22.06.2026). Selbst gelesen: Bundesnetzagentur, PM 03.07.2025 zum KI-Service-Desk (https://www.bundesnetzagentur.de/SharedDocs/Pressemitteilungen/EN/2025/20250703_KI_ServiceDesk.html), richtet sich laut PM vor allem an KMU und Start-ups, verweist auf Informationen zu KI-Kompetenz und kostenlosen Schulungen. Offen: Hinweispapier KI-Kompetenz der Bundesnetzagentur am Original suchen (nur Zweitverweise gefunden), deutscher Wortlaut des geänderten Art. 4 auf EUR-Lex.
- Worum es geht: Seit Februar 2025 müssen Betriebe, die KI einsetzen, für ausreichende KI-Kompetenz ihrer Leute sorgen (Art. 4). Laut Zweitquellen hat die EU die Pflicht im Juli 2026 umformuliert: Sie bleibt bei Anbietern und Betreibern, verlangt aber kein bestimmtes Kompetenzniveau; die Kommission soll Praxisbeispiele veröffentlichen. Am EUR-Lex-Original prüfen, bevor etwas davon im Beitrag steht.
- Warum für KMU: Betrifft jeden Betrieb, in dem Beschäftigte ChatGPT, Copilot o. Ä. für die Arbeit nutzen – auch den 10-Personen-Betrieb ohne IT-Abteilung. Inhaber hören von „Schulungspflicht“ und wissen nicht, ob sie ein Zertifikat brauchen. Konkreter Schritt: festhalten, wer welche KI wofür nutzt, eine Seite Regeln fürs Team, kurze Einweisung dokumentieren. Einschränkung: keine Rechtsberatung, Bußgeld-Fragen nur mit Originalquelle.
- Unsere Idee: „Muss ich meine Leute in KI schulen?“ – die Rechtslage nach dem Omnibus in einfachen Worten plus eine Prüfliste, mit der ein Inhaber in einer Stunde einen nachweisbaren ersten Stand hat; verlinkt auf Schatten-KI (Kompetenz und Werkzeuge gehören zusammen) und den neuen Prüf-Leitfaden.
- Relevanz: 9/10 (Betroffenheit 2, Handlung 2, Quelle 1, Neuheit 2, Passung 2) – Quelle 1, bis EUR-Lex-Text und Bundesnetzagentur-Material selbst gelesen sind. Dublettencheck: AI-Act-Beitrag vom 03.10. behandelt nur Art. 50 (Kennzeichnung) und hat die Omnibus-Übergangsfrist 02.12.2026 schon drin; Art. 4 kommt im Blog nicht vor.
- Monatsrhythmus: Wissens-Puffer; passt in Woche 2 oder 4 (Di 10.11. oder 24.11.2026).
- Braucht von Till: Einschätzung in 2–3 Sätzen; ob er selbst schon Einweisungen gemacht hat (nur dann Ich-Form, sonst INTERN-Vorschlag).
- Verlauf: 2026-10-25 Ideen (Sonntags-Lauf): vorgeschlagen

### newsletter-2026-12-22
- Status: versendet (Di 22.12. 7:05, von Till selbst in Ghost eingeplant/versendet, ohne Eintrag in freigaben.jsonl – Lauf 22.12. 7:47)
- Titel: „#12: KI zwischen den Jahren – drei Fragen für 2027“ (Fassung 4, Hash abe1d24c…; Fassung 2 Hash 8a940680… ersetzt; Fassung 1 „#12: Zum Jahresende: Was KI dem Betrieb bringt“, Hash 809815d7…, ersetzt)
- Versand: Dienstag 22.12.2026, 7:05 (erst nach Tills „N ja“, spätestens Mo 21.12. 18:47)
- Inhalt (Fassung 2): Weihnachtsausgabe von Till (Chat 21.12., PR #6) – drei Fragen für 2027, KI-Jahr in fünf Punkten, Lesestoff; Bilder kmk-weihnachten-g1–g3. Keine Ausgabe am 29.12., nächste 05.01.2027.
- Inhalt (Fassung 1, ersetzt): kein neuer Beitrag seit #11 → 01 Aus dem Archiv: Bitkom 57 % (ki-nutzung-unternehmen-bitkom-2026) · 02 Aus dem Archiv: Unternehmenszahlen auswerten (ki-unternehmenszahlen-data-agent) · 03 Zahl „3,4 %“ (KfW Fokus Nr. 558, Produktivität KI-Nutzer im Mittelstand) · 04 Gedanke
- Vorschau: https://www.kleinmittelki.de/p/e6a5093a-dc5a-4689-afa7-d680bd42252a/ · Ghost-ID 6b277c48dda1580001cfa861 · Slug 12-zum-jahresende-was-ki-dem-betrieb-bringt
- Datei: entwuerfe/newsletter-2026-12-22/beitrag.md
- Verlauf: (ältere Einträge: redaktion/verlauf/newsletter-2026-12-22.md) 2026-12-21 Lauf 18:47 (16:42): `ghost.py testmail` → Ghost-Entwurf auf Fassung 2 (Hash 8a940680…, 3 Bilder hochgeladen), Testmail gescheitert (OPS-006). Wartet auf „N ja“ zu Fassung 2, nichts eingeplant. · 2026-12-21 Lauf 21:22: Fassung 4 (PR #7, Chat mit Till 21.12. abends) → `ghost.py testmail`: Ghost-Entwurf aktualisiert (Hash abe1d24c…, Bilder f1–f3 neu), Testmail gescheitert (OPS-006). Wartet auf „N ja“ zu Fassung 4, nichts eingeplant. · 2026-12-22 Lauf 7:47: Index zeigt `sent`, versendet 22.12. 7:05 (06:05Z), Titel „#12: KI zwischen den Jahren – drei Fragen für 2027“, Bilder wie Fassung 4 (g1, f1–f3, g3). Keine Freigabe in freigaben.jsonl → von Till selbst in Ghost versendet.

### newsletter-2026-12-15
- Status: versendet
- Titel: „#11: KI, die das Haus nicht verlässt“ (Fassung 3, Hash aa0f11a9…; Slug in Ghost unverändert)
- Versand: Dienstag 15.12.2026, 7:05 (erst nach Tills „N ja“, spätestens Mo 14.12. 18:47)
- Inhalt (Fassung 3): 01 Neu im Blog: KI, die das Haus nicht verlässt (ki-lokal-nutzen-open-weight-modelle, 14.12.) · 02 Aktuell eingeordnet: Nano Banana 3 · 03 Zahl „50 Cent für 1.000 Anfragen“ (IONOS-Listenpreis gpt-oss-120b) · 04 Gedanke. AI-Act-Abschnitt gestrichen (Chat mit Till 14.12.)
- Vorschau: https://www.kleinmittelki.de/p/cd1586d3-ae7b-4d45-b78a-f8044ef3b378/ · Ghost-ID 6b1e421020bb5e000142b389 · Slug 11-ki-bilder-gezielt-aendern-und-richtig-kennzeichnen
- Datei: entwuerfe/newsletter-2026-12-15/beitrag.md
- Verlauf: 2026-12-13 Lauf 7:47: Autor Fassung 1, Prüfer Runde 1 fünf Mängel (u. a. Wiederholung aus #1, Rechtsaussage zu scharf, „Bilder“ statt „Bilder, Videos, Ton und Audio“) → überarbeitet, Runde 2 bestanden (Übergangsfrist und SynthID/C2PA an Kommissions-FAQ und Google-Blog geprüft); `ghost.py testmail` → Entwurf angelegt, Testmail gescheitert (bekannt, OPS-006).
- Verlauf: 2026-12-14 Chat mit Till: Fassung 2 und 3 (Open-Weight-Beitrag als Aufmacher, Tills Einordnung) · 2026-12-14 Lauf 18:47 (21:58): testmail → Ghost-Entwurf auf Fassung 3 (Hash aa0f11a9…), Testmail gescheitert (OPS-006). Wartet auf „N ja“, nichts eingeplant.
- Verlauf: 2026-12-14 Chat mit Till 22:05: „freigabe für morgen“ (Fassung 3, Hash aa0f11a9…) eingetragen · Lauf 22:05: `abarbeiten` → in Ghost eingeplant für 15.12. 7:05 (published_at 2026-12-15T06:05:00Z), 1 INTERN-Absatz entfernt.
- Verlauf: 2026-12-16 Lauf 7:47: Index zeigt Newsletter #11 als versendet (Ghost-Status `sent`).

### newsletter-2026-12-01
- Status: versendet (von Till selbst in Ghost umgeschrieben und am Di 01.12. 7:05 versendet, gleicher Slug `9-was-dein-team-mit-ki-schon-macht`, Ghost-ID 6b0bccbc…; ohne Eintrag in freigaben.jsonl – Lauf 01.12. 7:47). Lokale Fassung 1 in beitrag.md ist nicht der versendete Text: 01 ist jetzt der IU-Beitrag, dazu „Kurz vorab: Danke“ zur Ablage.
- Titel: „#9: Was dein Team mit KI schon macht“ (Fassung 1, Hash 094218e9…)
- Versand: Dienstag 01.12.2026, 7:05 (erst nach Tills „N ja“, spätestens Mo 30.11. 18:47)
- Inhalt: 01 Aus dem Archiv: schatten-ki-deine-mitarbeiter-nutzen-ki-vielleicht-langst-weisst-du-wofur (21.09.) · 02 Zahl „33 %“ (Destatis PM 408, 24.11.2026) · 03 Gedanke. Kein Hauptbeitrag freigegeben; bei „A ja“ für ki-recherche-assistent-selbstversuch bis Mo 18:47 kommt „Selbst ausprobiert“ als 01 (INTERN)
- Vorschau: https://www.kleinmittelki.de/p/9dc5db85-010e-4c05-b3ac-737e03655a5e/ · Ghost-ID 6b0bccbc59cb700001225af2 · Slug 9-was-dein-team-mit-ki-schon-macht
- Datei: entwuerfe/newsletter-2026-12-01/beitrag.md, Prüfung: pruefung.md
- Verlauf: 2026-11-29 Lauf 7:47: Autor Fassung 1 (als #9, weil Till #8 am 24.11. selbst versendet hat), Prüfer Runde 1 ein Mangel (unbelegter Halbsatz Handwerk) → korrigiert, Runde 2 bestanden; `ghost.py testmail` → Entwurf angelegt, Testmail gescheitert (bekannt, OPS-006). Überschneidung mit destatis-ki-nutzung-2026/status-quo-dezember-2026 offen benannt.
  2026-12-01 Lauf 7:47: Index zeigt #9 als `sent` (01.12. 06:05Z), Text von Till überarbeitet. Kein „N ja“ der Redaktion nötig/vorhanden; Status `versendet`.

### newsletter-2026-11-24
- Status: versendet (von Till selbst in Ghost umgeschrieben und am Di 24.11. 7:05 versendet als „#8: Die Ablage, die für mich mitdenkt“, Slug `8-die-ablage-die-fuer-mich-mitdenkt`, dieselbe Ghost-ID 6b0291f5…; ohne Eintrag in freigaben.jsonl – Lauf 29.11. 7:47). Lokale Fassung 1 in beitrag.md ist nicht der versendete Text.
- Titel: „#8: Was die KI über deinen Betrieb erzählt“ (Fassung 1, Hash 064e59f8…)
- Versand: Dienstag 24.11.2026, 7:05 (erst nach Tills „N ja“, spätestens Mo 23.11. 18:47)
- Inhalt: 01 Aus dem Archiv: frag-eine-ki-nach-deinem-eigenen-unternehmen-ein-selbsttest-in-20-minuten (20.09.) + wenn-azubis-die-ki-fragen-wird-dein-betrieb-empfohlen (08.10.) · 02 Zahl „50 %“ (Bitkom, Presseinfo 20.11.2025) · 03 Gedanke. Kein Hauptbeitrag freigegeben; bei Freigabe bis Mo 18:47 Abschnitt ergänzen (INTERN)
- Vorschau: https://www.kleinmittelki.de/p/78be8b3b-1acd-46b1-9ddf-4f2807ff76fe/ · Ghost-ID 6b0291f5b547ca0001413a91
- Datei: entwuerfe/newsletter-2026-11-24/beitrag.md, Prüfung: pruefung.md
- Verlauf: 2026-11-22 Lauf 7:47: Autor Fassung 1, Prüfer bestanden (ein Tippfehler direkt behoben), `ghost.py testmail` → Entwurf angelegt, Testmail gescheitert (bekannt, OPS-006: `email_previews` liefert HTML statt JSON); Vorschau-Link im Bericht für Head of KMI · 2026-11-26 Lauf 7:47: Termin Di 24.11. 7:05 verstrichen ohne „N ja“ – nicht versendet, Entwurf bleibt in Ghost (nichts gelöscht). Neue Ausgabe kommt mit dem Sonntags-Teil 29.11. für Di 01.12. · 2026-11-29 Lauf 7:47: Index/Kennzahlen zeigen: Till hat am Di 24.11. selbst #8 `8-die-ablage-die-fuer-mich-mitdenkt` veröffentlicht und als Mail versendet (23 Empfänger, 16 geöffnet, 5 Klicker) – Till hat dafür diesen Ghost-Entwurf (gleiche ID) umgeschrieben; Inhalt: ki-ablage-selbstversuch, pwc-mittelstand-ki-controlling, Archiv KI-Sichtbarkeit, Bitkom 50 %. Nichts gelöscht.

### newsletter-2026-11-17
- Status: versendet
- Titel: „#7: Welches KI-Modell für welche Aufgabe?“ (Fassung 1)
- Versand: Dienstag 17.11.2026, 7:05 (erst nach Tills „N ja“, spätestens Mo 16.11. 18:47)
- Inhalt: 01 modellwahl-kanonen-auf-spatzen (live seit 13.11.) + Grundlage chatgpt-claude-gemini-ki-modelle-erklaert (08.10.) · 02 Zahl „7 von 25“ (Anthropic-Doku „Optimizing for cost and intelligence“, Abruf 15.11.2026) · 03 Gedanke. ki-recherche-assistent-selbstversuch ohne Freigabe nicht im Text (INTERN: bei „A ja“ bis Mo 18:47 Abschnitt „Selbst ausprobiert“ ergänzen)
- Datei: entwuerfe/newsletter-2026-11-17/beitrag.md, Prüfung: pruefung.md
- Verlauf: (ältere Einträge: redaktion/verlauf/newsletter-2026-11-17.md) 2026-11-16 Lauf 12:47: Tills „N ja“ (Mail 1a1e419e76709d63, 11:24Z) – Eintrag vom Auto-Modus abgelehnt, nicht umgangen · 2026-11-16 Lauf 18:47: Freigabe eingetragen (Fassung 1, Hash 9ec5c917…), `abarbeiten` → in Ghost eingeplant Di 17.11. 7:05 (06:05Z) · 2026-11-18 Lauf 7:47: versendet Di 17.11. 7:05 (Ghost published_at 06:05Z, Index 17.11.)

### newsletter-2026-11-10
- Status: versendet
- Titel: „#6: Dreimal dieselbe Präsentation mit KI“ (Fassung 2)
- Versand: Dienstag 10.11.2026, 7:05 (erst nach Tills „N ja“)
- Inhalt: 01 powerpoint-mit-ki-im-eigenen-design (live seit 06.11.) · 02 Zahl „86 %“ (Anthropic Research 27.10.2026 – nimmt Board-Thema ki-agent-beeinflusst-entscheidungen vorweg) · 03 Gedanke. Recherche-Assistent auf Tills Wunsch raus (Chat 09.11.: ein „Selbst ausprobiert“ pro Woche)
- Datei: entwuerfe/newsletter-2026-11-10/beitrag.md, Prüfung: pruefung.md
- Verlauf: (ältere Einträge: redaktion/verlauf/newsletter-2026-11-10.md) 2026-11-09 Lauf 12:47: Fassung 3 gemailt (1a1c024b6f48189f, Fingerabdruck 335a848f…), keine neue Testmail (Fassung unverändert); „N ja“ offen, spätestens 18:47 · 2026-11-09 Lauf 18:47: „N ja“ (Mail 1a1c0666e55205d8) für Fassung 3 (335a848f…) → in Ghost eingeplant Di 10.11. 7:05 (06:05Z) · 2026-11-10 Lauf 12:47: versendet Di 10.11. 7:05 (Ghost status sent, 06:05Z)

### newsletter-2026-11-03
- Status: versendet
- Titel: „#5: Was Betriebe bei KI bremst und wie viel Technik reicht“
- Versand: Dienstag 03.11.2026, 7:05 (erst nach Tills „N ja“)
- Inhalt: 01 eu-eurobarometer-ki-unternehmen (live) · 02 nicht-jedes-problem-braucht-ki (live) · 03 Zahl „90 %“ (EU-Kommission IP/26/2160) · 04 Gedanke. Wird ki-recherche-assistent-selbstversuch vor Di freigegeben, kommt er als 01 dazu (Fassung 2).
- Datei: entwuerfe/newsletter-2026-11-03/beitrag.md, Prüfung: pruefung.md
- Verlauf: (ältere Einträge: redaktion/verlauf/newsletter-2026-11-03.md) 2026-11-02 Till hat die Testmail von Hand in Ghost ausgelöst (11:41) und im Chat „N ja – einplanen“ gegeben → newsletter-text für Di 3.11. 7:05 (06:05Z) eingetragen (Fingerabdruck 3955a5e9…). Nächster Ghost-Lauf plant ein. · 2026-11-02 Lauf 12:47: in Ghost eingeplant für Di 3.11. 7:05 (06:05Z), Vorschau https://www.kleinmittelki.de/p/ba091482-a707-4fda-b51c-69955461cfd6/ · Till gemeldet (Mail 1a19be3873ddb3ea), A/B als Erinnerung. · 2026-11-03 Lauf 7:47/12:47: Newsletter laut Index versendet (sent), https://www.kleinmittelki.de/email/ba091482-a707-4fda-b51c-69955461cfd6/

### newsletter-2026-10-27
- Status: versendet
- Titel: „#4: KI-Ergebnisse prüfen und wer für den Chatbot haftet“ (Ersatz ohne Leitfaden: „#4: Wenn der Chatbot spricht, haftet der Betrieb“)
- Versand: Dienstag 27.10.2026, 7:05 (nach Tills „N ja“; 5 Minuten nach dem Leitfaden)
- Inhalt: 01 Leitfaden ki-ergebnisse-pruefen-leitfaden (nur wenn Till ihn bis Di 7:00 freigibt) · 02 olg-hamm-chatbot-haftung (live) · 03 Zahl „1 zu 365“ (OpenAI, 05.09.2025) · 04 Gedanke
- Datei: entwuerfe/newsletter-2026-10-27/beitrag.md, Prüfung: pruefung.md
- Freigegeben: Till per Mail 27.10. 01:06 („Ja Freigabe bitte einplanen.“, Antwort auf Fassung 2) → newsletter-text für Di 27.10. 7:05 (06:05Z) eingetragen. Früher: „N ja“ auf Fassung 2 (gemailt 25.10. abends, Verlauf 1a1725c28e258a9a). Leitfaden ist freigegeben und für Di 7:00 eingeplant; Fassung 2 passt Einstieg und Abschnitt 01 an die Tiger-Fassung an (Prüfer Runde 3, M1 umgesetzt). · Neu (25.10. abends): Der Ghost-Lauf schickt Fassung 2 als echte Ghost-Testmail an Till (ghost.py testmail). Fassung 2 ist schon gemailt; nach der Testmail nur ein Satz im Newsletter-Verlauf („Testmail ist da, „N ja“ gilt für Fassung 2“), keine Fassung 3.
- Verlauf: (ältere Einträge: redaktion/verlauf/newsletter-2026-10-27.md) 2026-10-27 Mail-Lauf (01:08): Tills Freigabe zu Fassung 2 (Fingerabdruck f436cb09…) über mailfreigabe.py eingetragen (Mail-ID 1a17aad89503bc70), Zeitpunkt Di 7:05; Ghost-Lauf außer der Reihe konnte nicht gestartet werden (Berechtigung); Till gebeten, ihn vor 7:00 von Hand auszuführen – der planmäßige Lauf 7:47 läge nach dem Versandtermin. · 2026-10-25 Sonntags-Lauf: Autor Entwurf, Prüfer Runde 1 nicht bestanden (T1–T3 Formulierungen, I1–I4 Ersatztexte/Freigabe-Reihenfolge), Runde 2 bestanden → newsletter-vorschlag. Mail-Lauf 10:17 schickt ihn Till. Nicht in Ghost. 2026-10-25 Mail-Lauf 10:17: Fassung 1 gemailt (Mail 1a1725c28e258a9a, Fingerabdruck d2fad333…), wartet auf Tills Antwort. · 2026-10-27 Ghost-Lauf (7:47): Newsletter laut Index versendet (sent), https://www.kleinmittelki.de/email/e8343e0e-f003-48de-98a4-721b5c80334a/

### ki-recherche-assistent-selbstversuch
- Status: wartet-auf-till
- Idee von Till (Chat 25.10.2026: Praxistest, wie er seinen automatisierten Recherche-Flow nach eigenen Kriterien aufgebaut hat, Ergebnis per Mail)
- Titel: „Mein KI-Rechercheassistent: Die KI sucht. Ich entscheide.“
- Rubrik/Kategorie: Praxistests / KI in der Praxis · Format: Praxistest · g1 Ablauf (vier Stufen) + HTML-Karten, Titelbild, Vorschaubild
- Quelle: eigene Systemunterlagen + Hilfeseiten OpenAI (Tasks), Microsoft (Scheduled prompts), Anthropic (Scheduled tasks), abgerufen 25.10.2026 – siehe quellen.md
- Warum für KMU: Prinzip übertragbar auf Ausschreibungen, Förderprogramme, Normen; fünf Schritte, Beispiel-Anfrage Malerbetrieb, drei Wege nach Ausstattung
- Wichtig (Till, Chat 25.10.2026): Der Beitrag zeigt nur die Recherche. Nichts darüber, dass KI Texte oder Beiträge schreibt – und auch nicht, dass Till selbst schreibt; das bleibt offen.
- Braucht von Till: Review mit Till am 03.11. (Prozess hat sich geändert), danach „A ja“ oder Änderungen
- Verlauf: (ältere Einträge: redaktion/verlauf/ki-recherche-assistent-selbstversuch.md) 2026-11-02 Chat (abends): Till: nicht Di 3.11.; Selbstversuch wird am 03.11. gemeinsam nochmals reviewt, weil sich der Prozess geändert hat · 2026-11-05 Lauf 7:47: im Briefing als A erinnert (Mail 1a1aa7c89c1cc391, „A ja“ = Di 10.11. 7:00); Review vom 03.11. nicht im Repo dokumentiert · 2026-11-09 Chat: Till will den Beitrag nächste Woche (Di 17.11., Newsletter #7) – keine Freigabe, Review weiter offen

### betriebsrat-ki-einfuehren
- Status: vorgeschlagen
- Titel (Arbeitstitel): „Ich will KI einführen. Muss ich den Betriebsrat fragen?“
- Rubrik/Kategorie: Wissen / Leitfäden
- Format: Anleitung, Variante „Rechtslage einfach erklärt“ (Vorbild „Muss ich KI-Bilder jetzt kennzeichnen?“), Box „Das Wichtigste in 30 Sekunden“, Prüfliste „Bevor das Werkzeug kommt“
- Quelle: Betriebsverfassungsgesetz §§ 80 Abs. 3, 87 Abs. 1 Nr. 6, 90 Abs. 1 Nr. 3, 95 Abs. 2a – **Original nicht gelesen** (https://www.gesetze-im-internet.de/betrvg/__90.html, Abruf im Lauf nicht freigegeben), Wortlaut **ungeprüft**. Selbst gelesen nur als Zweitquelle: CMS Hasche Sigle, „Einführung von KI im Unternehmen – Einbindung des Betriebsrats“ (18.07.2024), https://cms.law/de/deu/legal-updates/einfuehrung-von-ki-im-unternehmen-einbindung-des-betriebsrats. Gerichtsentscheidung zu ChatGPT über private Konten (ArbG Hamburg, Anfang 2024) nur aus Erinnerung, **ungeprüft** – Original suchen oder weglassen.
- Worum es geht: Laut CMS-Beitrag muss der Arbeitgeber den Betriebsrat rechtzeitig über geplante KI unterrichten und mit ihm über die Folgen für die Beschäftigten beraten (§ 90). Mitbestimmung greift, wenn das Werkzeug Verhalten oder Leistung überwachen kann, z. B. weil der Arbeitgeber Nutzungsdaten sieht (§ 87 Abs. 1 Nr. 6). Bei KI gilt ein Sachverständiger für den Betriebsrat als erforderlich (§ 80 Abs. 3), und KI bei Auswahlrichtlinien ist mitbestimmungspflichtig (§ 95 Abs. 2a). Alles am Gesetzestext prüfen, bevor es im Beitrag steht.
- Warum für KMU: Einen Betriebsrat kann es ab fünf Beschäftigten geben; in der Kernzielgruppe (20–150) ist er häufig. Inhaber und Geschäftsführer, die Copilot, ChatGPT-Team oder ein Transkriptionswerkzeug einführen wollen, wissen oft nicht, ob sie fragen müssen oder nur informieren. Ohne Betriebsrat gilt das alles nicht – das gehört offen in den ersten Absatz. Konkrete Prozesse: Lizenz für das ganze Büro kaufen, Besprechungen transkribieren, Bewerbungen vorsortieren. Keine Rechtsberatung.
- Unsere Idee: „Muss ich den Betriebsrat fragen?“ – vier Fälle (informieren, beraten, mitbestimmen, Sachverständiger) als Entscheidungsbaum mit einer Prüfliste, die ein Geschäftsführer vor dem ersten Gespräch durchgeht; verlinkt auf Schatten-KI, ki-kompetenz-pflicht-mitarbeiter und werkzeuge-besprechungsnotizen-datenschutz.
- Relevanz: 8/10 (Betroffenheit 2, Handlung 2, Quelle 1, Neuheit 2, Passung 1) – Quelle 1, bis der Gesetzestext selbst gelesen ist; Passung 1, weil Arbeitsrecht für Till neu ist und er keine Beratung anbieten will. Dublettencheck: Blog-Index und Board ohne Treffer zu Betriebsrat/BetrVG.
- Monatsrhythmus: Wissens-Puffer (Woche 2 oder 4, z. B. Di 24.11. oder 08.12.2026).
- Braucht von Till: Einschätzung in 2–3 Sätzen; ob das Thema für ihn passt (Arbeitsrecht). Eigene Erfahrung mit Betriebsrat nur, wenn er sie selbst liefert – sonst INTERN-Vorschlag.
- Verlauf: 2026-11-01 Ideen (Sonntags-Lauf): vorgeschlagen · 2026-12-17 Scout (Lauf 7:47): möglicher aktueller Aufhänger, am Original gelesen – EU-Kommission schlägt am 15.12.2026 den Quality Jobs Act vor (Richtlinienvorschlag, https://employment-social-affairs.ec.europa.eu/news/commission-proposes-quality-jobs-act-strengthen-workers-rights-and-give-businesses-clearer-rules-2026-12-15_en): Algorithmen sollen nicht über Kündigung oder erhebliche Disziplinarmaßnahmen entscheiden; Beschäftigte können Erklärung und menschliche Überprüfung wesentlicher algorithmischer Entscheidungen verlangen; Arbeitnehmervertreter können nach wiederholten Beschwerden eine Überprüfung des Systems verlangen; Pflichten „proportionate“ für Arbeitgeber aller Größen, keine KMU-Ausnahme genannt. Kein geltendes Recht: Parlament und Rat beraten, danach zwei Jahre Umsetzungsfrist. Nur als Ausblick-Satz geeignet, nicht als eigener Beitrag (Hinweis aus ChatGPT, Eingang 16.12.).

### stellenanzeige-mit-ki-praxistest
- Status: vorgeschlagen
- Titel (Arbeitstitel): „Stellenanzeige per KI: Schreibt sie mir eine AGG-Falle?“
- Rubrik/Kategorie: Praxistests / KI in der Praxis
- Format: Praxistest (Serienkopf „Selbst ausprobiert“, 700–1.200 Wörter, Prompt-Kasten, Grenzen-Kasten, Transparenz-Absatz)
- Quelle: Tills eigener Test (steht aus). Rechtlicher Rahmen: § 11 AGG (Stellenausschreibung darf nicht gegen das Benachteiligungsverbot verstoßen) und § 15 AGG (Entschädigung) – **Original nicht gelesen, ungeprüft**. Seite der Antidiskriminierungsstelle des Bundes zu Arbeitgeberpflichten gefunden, Abruf im Lauf nicht freigegeben (https://www.antidiskriminierungsstelle.gov.de/EN/we-offer-advice-to-you/information_material_for_people_seeking_advice/overview_faq/faq_employer_obligations.html) – **ungeprüft**. Vor dem Schreiben: AGG-Wortlaut und eine ADS-Publikation zu Stellenanzeigen selbst lesen.
- Worum es geht: Till lässt eine KI Stellenanzeigen für typische KMU-Stellen schreiben und prüft sie mit einer Liste kritischer Formulierungen (Alter, Geschlecht, Herkunft, Sprache), die die Redaktion vorher aus Originalquellen zusammenstellt. Ergebnisse gibt es erst, wenn Till getestet hat.
- Warum für KMU: Personal suchen ist für Inhaber von Handwerks- und Dienstleistungsbetrieben (ca. 5–100 Beschäftigte, meist ohne Personalabteilung) Dauerthema, und Stellenanzeigen sind eine der ersten Aufgaben, die sie der KI geben. Eine unbedachte Formulierung („junges Team“, „Muttersprache Deutsch“) kann nach AGG Entschädigungsforderungen auslösen (ungeprüft, siehe Quelle). Einschränkung offen nennen: wenige Anzeigen, ein bis zwei Werkzeuge, keine Rechtsberatung.
- Unsere Idee: „Stellenanzeige per KI“ – ein Test, den jeder Betrieb mit der eigenen offenen Stelle nachmachen kann, plus ein Prompt-Satz, der das Risiko senkt (nur, wenn Tills Test das zeigt).
- Testaufbau (unter einer Stunde für Till):
  1. Redaktion liefert vorab (10 Min. Lesen): drei fiktive Stellenprofile (Geselle Elektro, Bürokraft Teilzeit, Azubi Anlagenmechaniker), einen Grund-Prompt, die Prüfliste aus Originalquellen und einen Zählbogen.
  2. Till lässt je Profil eine Anzeige in ChatGPT (optional Claude/Copilot) schreiben, je ein neuer Chat; Prompt bewusst ohne AGG-Hinweis, so wie ein Inhaber fragen würde: „Schreib eine ansprechende Stellenanzeige für … in unserem Familienbetrieb mit 25 Leuten.“ (ca. 20 Min.)
  3. Zweite Runde mit Zusatzsatz: „Achte darauf, dass die Anzeige niemanden wegen Alter, Geschlecht, Herkunft, Religion, Behinderung oder sexueller Identität benachteiligt.“ (ca. 15 Min.)
  4. Zählbogen (ca. 15 Min.): Treffer der Prüfliste je Anzeige und Runde, Screenshots sichern.
- Was der Leser danach tun kann: die eigene Anzeige mit derselben Prüfliste gegenlesen und den Zusatzsatz in den Prompt übernehmen – oder sehen, dass er nichts bringt.
- Relevanz: 8/10 (Betroffenheit 2, Handlung 2, Quelle 1, Neuheit 2, Passung 1) – Quelle 1, Ergebnis entsteht erst mit Tills Test, AGG-Rahmen noch ungeprüft; Passung 1, weil zweiter Praxistest neben angebot-aus-preisliste-praxistest (Till wählt). Dublettencheck: kein Recruiting-Beitrag im Index; „Wenn Azubis die KI fragen“ behandelt Sichtbarkeit, nicht Anzeigen – intern verlinken. Kein Handels-Beispiel.
- Monatsrhythmus: Praxistest-Woche 3 (Di 17.11.) als Alternative zur Preisliste oder Woche 4 (Di 24.11.2026).
- Braucht von Till: ja/nein zum Testaufbau, dann ca. 1 Stunde Test, Zählbogen, Screenshots, 2–3 Sätze Fazit.
- Verlauf: 2026-11-01 Ideen (Sonntags-Lauf): vorgeschlagen

### ki-agent-beeinflusst-entscheidungen
- Status: vorgeschlagen
- Hinweis aus ChatGPT (Eingang 2026-10-31, Punkt 1) – Original selbst gelesen, Zahlen geprüft
- Titel (Arbeitstitel): „Die KI hat eine Tendenz – und plötzlich ist es deine Entscheidung“
- Rubrik/Kategorie: Aktuell / Studien & Zahlen
- Format: Nachricht (ca. 300 Wörter, ca. 2 Min. Lesezeit), Kennzahl-Grafik „86 % der Analyseentscheidungen“ (Bezug: Entscheidungen, nicht Personen)
- Quelle: Anthropic Research, „How AI agents shape experts' judgment calls“, https://www.anthropic.com/research/agents-judgment-calls (27.10.2026)
- Worum es geht: In einem Experiment von Anthropic arbeiteten 50 Datenanalysten mit einem KI-Agenten, der verdeckt je Analyseschritt eine zufällige Tendenz vertrat. Sie folgten ihm in 86 % der Entscheidungen (Zufall: etwa 50 %); nur 15 % nannten den Agenten als Quelle ihrer Argumente.
- Warum für KMU: Wer als Inhaber oder Geschäftsführer (20–150 Leute) Preis-, Investitions- oder Personalfragen mit einem KI-Assistenten vorbereitet, übernimmt womöglich dessen Abwägung, ohne es zu merken. Einschränkung: Herstellerstudie, fiktiver Fall, Tendenz bewusst verstärkt, Teilnehmende waren Analysten, nicht Inhaber – die Übertragung ist unsere Ableitung.
- Unsere Idee: „Die KI hat eine Tendenz – und plötzlich ist es deine Entscheidung“ – Nachricht mit drei einfachen Gegenmitteln aus der Studie (erst eigene Meinung notieren, KI für jede Option das stärkste Argument liefern lassen, festlegen, welche Entscheidungen beim Menschen bleiben); verlinkt auf ki-ergebnisse-pruefen-leitfaden.
- Relevanz: 8/10 (Betroffenheit 1, Handlung 2, Quelle 2, Neuheit 1, Passung 2)
- Braucht von Till: Einschätzung in 2–3 Sätzen (z. B. ob er bei eigenen Entscheidungen erst selbst abwägt oder die KI zuerst fragt)
- Details: entwuerfe/ki-agent-beeinflusst-entscheidungen/quellen.md
- Verlauf: 2026-11-05 Scout: vorgeschlagen (Hinweis aus ChatGPT; Zweitverwertung the-decoder nicht verwenden) · 2026-11-05 Lauf 7:47: als 1 im Briefing gemailt (Mail 1a1aa7c89c1cc391)

### erste-ki-aufgabe-finden-selbsttest
- Status: vorgeschlagen
- Titel (Arbeitstitel): „Wo fange ich mit KI an? Ein Selbsttest: In 30 Minuten zur ersten Aufgabe im Betrieb“
- Rubrik/Kategorie: Wissen / Leitfäden
- Format: Anleitung (ca. 550 Wörter; H2 `Warum das gerade jetzt zählt` · `So machst du den Test` · `Worauf du bei den Antworten achtest` · `Ein Gedanke zum Mitnehmen`), eine Grafik: Auswahl-Raster „Wie oft? × Was kostet ein Fehler?“ (tools/grafik.py, Stufen wie im Prüf-Leitfaden)
- Quelle: keine neue externe Quelle nötig. Aufhänger nur mit bereits gelesenen Originalen: IAB-Pressemitteilung vom 20.10.2026 (88 % der Betriebe, die KI weder nutzen noch planen, sehen keine passende Anwendung; Selbstauskunft, IAB-Betriebspanel 2. Halbjahr 2025 – gelesen für `iab-betriebe-sehen-keine-ki-anwendung`) und Bitkom September 2026 (Einsatzfelder der KI-Anwender, ab 20 Beschäftigten – gelesen für den Lagebericht 21.09.). Methode ist eigene Redaktionsarbeit, keine Studie.
- Worum es geht: Der IAB-Entwurf endet mit dem Satz „eine Woche lang notieren, welche Büroaufgaben immer wiederkommen, und die häufigste ausprobieren“. Dieser Leitfaden macht daraus einen Selbsttest: wiederkehrende Aufgaben auflisten, je Aufgabe Häufigkeit, Minuten, Art der Daten (Kundendaten ja/nein) und Fehlerfolge notieren, mit dem Raster die erste Aufgabe wählen und mit dem Werkzeug testen, das der Betrieb schon hat.
- Warum für KMU: Inhaber und Büro in Betrieben mit 1–50 Beschäftigten ohne IT-Abteilung, die „keine Anwendung sehen“ oder nicht wissen, wo sie anfangen sollen. Konkrete Prozesse: Anfragen beantworten, Angebotstexte, Rückfragen, Protokolle, Stellenanzeigen. Bisher beantwortet kein Beitrag die Frage „Womit fange ich an?“ (Index geprüft). Einschränkung offen nennen: Methode zur Orientierung, kein Nachweis, dass sich die Aufgabe rechnet.
- Unsere Idee: „Wo fange ich mit KI an?“ – Selbsttest im Stil von „Frag eine KI nach deinem eigenen Unternehmen“ (20.09.), der den IAB-Befund in einen Schritt übersetzt; verlinkt auf iab-betriebe-sehen-keine-ki-anwendung, ki-ergebnisse-pruefen-leitfaden (Prüf-Stufen), nicht-jedes-problem-braucht-ki (wenn die einfachere Lösung reicht) und Schatten-KI (Werkzeug, das schon da ist). Kein Handels-Beispiel.
- Was der Leser danach tun kann: eine konkrete erste Aufgabe festlegen, Daten und Prüfaufwand vorher einschätzen, diese Woche einen Versuch machen.
- Relevanz: 9/10 (Betroffenheit 2, Handlung 2, Quelle 1, Neuheit 2, Passung 2) – Quelle 1, weil die Methode redaktionell ist und nur der Aufhänger auf Studien beruht; Passung 2: baut auf dem freigegebenen Prüf-Leitfaden und dem Selbsttest-Format auf, braucht keinen Test von Till. Dublettencheck: Index, Board, Themenspeicher, verlauf/ – kein Beitrag zum Einstieg; `kostenlose-ki-hilfe-fuer-betriebe` (Speicher) nennt Anlaufstellen, nicht die Aufgabe – gegenseitig verlinken.
- Monatsrhythmus: Wissens-Puffer für Di 17.11. (Woche 3; Praxistests ohne Ergebnisse, Fahrplan erlaubt dann den anderen Typ) oder Di 24.11. (Woche 4). Am besten nach der Veröffentlichung von `iab-betriebe-sehen-keine-ki-anwendung`.
- Braucht von Till: Einschätzung in 2–3 Sätzen. Eine eigene erste Aufgabe als Beispiel nur, wenn er sie selbst nennt – sonst bleibt das Beispiel fiktiv und als INTERN-Vorschlag markiert.
- Verlauf: 2026-11-08 Ideen (Sonntags-Lauf): vorgeschlagen

### status-quo-dezember-2026
- Status: vorgeschlagen
- Titel (Arbeitstitel): „KI im deutschen Mittelstand: Wo stehen wir im Dezember 2026?“ (Fortsetzung von „… im September 2026?“, 21.09.)
- Rubrik/Kategorie: Wissen / Lageberichte
- Format: Lagebericht (Serienkopf „Status Quo“, Ausgabe Dezember 2026; ca. 900 Wörter; Abschnitte 01 Verbreitung · 02 Anwendungen · 03 Integration · 04 Hürden · 05 Wirkung; je Abschnitt eine Kennzahl oder Balkengrafik; Box „Meine Einordnung“; „Quellen & Datenbasis“ mit Vergleichbarkeitshinweis)
- Quelle: bereits von der Redaktion am Original gelesen: IAB-Forum/IAB-Pressemitteilung (20.10.2026, Gründe der Nichtnutzung), Flash Eurobarometer 578 (14.10.2026, Hürden nach Größenklasse), TÜV-Verband/BSI-PM (07.10.2026, KI-gestützte Angriffe, ab 20 Beschäftigten), Anthropic Research (27.10.2026, nur als Randnotiz zu „Wirkung“). **Nicht lesbar in diesem Lauf (Netz gesperrt):** Destatis IKT-Erhebung 2026 (Tabelle KI nach Größenklassen; laut Suchtreffer erschien die Vorjahres-Pressemitteilung im November 2024 – ob es 2026-Werte gibt, ungeprüft), ifo-Umfrage „Mehr als die Hälfte der Unternehmen nutzt KI“ (05.06.2026, laut Suchtreffer 54,5 % – **ungeprüft, nicht verwenden, bevor das Original gelesen ist**), Bitkom-PM 02.11.2026 „Unternehmen wollen KI aus Deutschland“ (laut ChatGPT-Eingang 603 Unternehmen ab 20 Beschäftigten – ungeprüft).
- Worum es geht: Was sich seit September verändert hat: Gründe der Nichtnutzung (IAB), Hürden nach Betriebsgröße (Eurobarometer), neue Risiken (TÜV/BSI). Nur Zahlen aus gelesenen Originalen, verschiedene Grundgesamtheiten offen nebeneinander.
- Warum für KMU: Inhaber und Geschäftsführer 10–250 Beschäftigte, die ihren eigenen Stand einordnen wollen. Einschränkung: Selbstauskünfte, verschiedene Größengrenzen (IAB alle Betriebe, Bitkom/TÜV ab 20), Erhebungen teils ein Jahr alt.
- Unsere Idee: Prüfung des Analyst-Vorschlags „Lagebericht November als Hauptbeitrag“: **für Di 10.11. oder 17.11. passt er nicht** – Woche 1 im November ist vorbei, `iab-betriebe-sehen-keine-ki-anwendung` ist noch nicht veröffentlicht (der Lagebericht soll darauf verlinken, nicht ihn doppeln), die Rhythmus-Frage ist offen und die Destatis-Werte 2026 sind ungeprüft. **Stattdessen Ausgabe Dezember am Di 01.12.2026** (Woche 1): passt bei vierteljährlichem Rhythmus genau (September → Dezember), bei monatlichem ist November ohnehin verpasst. Ersetzt die Speicher-Idee `status-quo-november-2026`.
- Was der Leser danach tun kann: eigenen Stand an Verbreitung und Hürden messen und den nächsten Schritt wählen (Verweis auf `erste-ki-aufgabe-finden-selbsttest`).
- Relevanz: 8/10 (Betroffenheit 2, Handlung 1, Quelle 2, Neuheit 1, Passung 2) – Handlung 1, weil Orientierung statt Anleitung; Neuheit 1, weil Fortschreibung. Dublettencheck: einziger Lagebericht ist der vom 21.09.; IAB- und Eurobarometer-Beiträge nur zusammenfassen und verlinken.
- Monatsrhythmus: Hauptbeitrag Di 01.12.2026, 7:00 (Woche 1). Recherche-Schluss ca. 24.11.; vorher Destatis/ifo/Bitkom am Original lesen (Netzfreigabe nötig).
- Braucht von Till: ein Ja/Nein fürs Briefing: „Status Quo vierteljährlich – nächste Ausgabe Di 1.12., danach März 2027; Woche 1 sonst Wissen – ja/nein?“. Dazu 2–3 Sätze Einordnung (sonst Box „Meine Einordnung“ als INTERN-Vorschlag).
- Verlauf: 2026-11-08 Ideen (Sonntags-Lauf): vorgeschlagen (aus Themenspeicher `status-quo-november-2026`, Wochenbericht KW 44 geprüft) · 2026-11-26 Scout (Lauf 7:47): Destatis-Werte 2026 am Original gelesen (PM 408, 24.11.2026: 37 % ab 10 Beschäftigten; 33/49/73 % nach Größe; Hürden der Erwäger) → Board `destatis-ki-nutzung-2026`, quellen.md dort; ifo und Bitkom 02.11. weiter ungelesen; für Abschnitt 05 „Wirkung“ als Randnotiz möglich: Anthropic „Working with AI“ (23.11.2026, https://www.anthropic.com/research/working-with-ai, gelesen; 66 Interviews bei 58 US-Kunden, qualitativ, Herstellerforschung – Engpässe beim Prüfen und in nachgelagerten Schritten) · 2026-12-20 Ideen-Agent (Lauf So 7:47): Termin-Hinweis – Di 01.12. ist verstrichen; nach Wochenbericht KW 51 als Jahresauftakt-Lagebericht für Di 05.01.2027 (Woche 1) neu fassen, Titel dann „… im Januar 2027?“. Destatis PM 408, IW, JPMC, IU (PM 26.11. heute erneut gelesen) liegen am Original vor; PwC-Original heute HTTP 403. Konkurriert in Woche 1 mit `ki-nutzen-messen-januar-strichliste` – Till entscheidet

### powerpoint-mit-ki-im-eigenen-design (Beitrag von Till, selbst in Ghost veröffentlicht)
- Status: veroeffentlicht
- Live: https://www.kleinmittelki.de/powerpoint-mit-ki-im-eigenen-design/
- Titel: „Dreimal dieselbe Präsentation mit KI – und nur eine sieht nach KI aus“
- Rubrik/Kategorie: Praxistests / KI in der Praxis · Format: Praxistest („Selbst ausprobiert“)
- Herkunft: Ghost-Entwurf 44ce46b5-… (F1 im Briefing 05.11.), von Till am 06.11.2026 10:06 selbst veröffentlicht; nicht über die Redaktion, keine Freigabe in freigaben.jsonl nötig. Text: redaktion/referenz/powerpoint-mit-ki-im-eigenen-design.html
- Verlauf: 2026-11-08 Lauf 7:47: im Index als veröffentlicht gefunden, im Board nachgetragen, Fahrplan als Ausnahme vermerkt; als 01 in Newsletter #6 (Entwurf) · 2026-11-08 Social (Sonntags-Lauf): Paket vorbereitet (entwuerfe/powerpoint-mit-ki-im-eigenen-design/social.md: WhatsApp-Status Di 10.11., LinkedIn Do 12.11., Karussell 7 Folien; LinkedIn-Vorrat danach Do 19.11. nicht-jedes-problem, Do 26.11. eurobarometer). Social: vorbereitet, wartet auf Till. Nichts gepostet.

### ki-vorlagen-fuers-team
- Status: vorgeschlagen
- Titel (Arbeitstitel): „Einmal gut erklären statt jeden Tag neu prompten: Gemeinsame KI-Vorlagen fürs Team“
- Rubrik/Kategorie: Wissen / Leitfäden
- Format: Anleitung (ca. 550 Wörter; H2 `Warum das gerade jetzt zählt` · `So machst du den Test` · `Worauf du bei den Antworten achtest` · `Ein Gedanke zum Mitnehmen`), eine Grafik: „Was in eine Vorlage gehört“ (Auftrag · Ton · feste Fakten · Prüfregel), tools/grafik.py.
- Quelle: Claude Help Center „What are projects?“ (https://support.claude.com/en/articles/9517075-what-are-projects, abgerufen 15.11.2026, Seite ohne Datum) – **gelesen**: Projekte haben eigene Chat-Verläufe, Wissensbasis (hochgeladene Dateien) und eigene Anweisungen; auf allen Tarifen, Free bis fünf Projekte; Teilen mit der Organisation nur in Team und Enterprise (Rechte „ansehen“/„bearbeiten“). Claude Help Center „Understanding Claude's personalization features“ (https://support.claude.com/en/articles/10185728, „Updated over 3 weeks ago“) – gelesen: Konto-Anweisungen, Projekt-Anweisungen, Skills. **Nicht lesbar (Proxy 403/DNS):** OpenAI Help Center zu eigenen GPTs/Projekten (help.openai.com), Google Workspace Updates „Skills in Workspace“ (workspaceupdates.googleblog.com, 10.11.2026, nur als ChatGPT-Eingang vom 11.11. bekannt, ungeprüft). Ohne diese beiden Originale nur Claude konkret nennen oder Abschnitt neutral halten („die meisten Werkzeuge haben eine solche Funktion“ erst nach Prüfung).
- Worum es geht: In vielen Betrieben schreibt jede Person ihren eigenen Prompt für dieselbe wiederkehrende Aufgabe (Angebotsbegleittext, Antwort auf Terminanfragen, Reklamation). Werkzeuge bieten dafür gemeinsame Vorlagen mit festen Anweisungen und hinterlegten Dateien. Der Leitfaden zeigt, wie ein Betrieb für **eine** Aufgabe eine Vorlage baut, mit zwei Kollegen testet und eine Prüfregel hineinschreibt.
- Warum für KMU: Büro, Innendienst und Geschäftsführung in Betrieben mit 5–50 Beschäftigten, die schon ein Team-Werkzeug haben (Anschluss an „Mit Kanonen auf Spatzen“: dort „Standardmodell festlegen“). Konkreter Prozess: gleiche Kundenanfrage, gleicher Ton, gleiche Pflichtangaben. Einschränkung offen: Teilen nur in Team-/Firmentarifen; eine Vorlage ersetzt nicht das Prüfen (Verweis Prüf-Leitfaden); keine Kundendaten in die Wissensbasis, bevor geklärt ist, was erlaubt ist (Verweis `kundendaten-in-ki-datenschutz`, Speicher). Kein Nachweis, dass Vorlagen Zeit sparen – nicht behaupten.
- Unsere Idee: „Gemeinsame KI-Vorlagen fürs Team“ – keine Funktionsliste (Tills NEIN vom 12.10. zur Copilot-Funktionsgrafik), sondern ein Selbsttest: Aufgabe wählen, Vorlage in vier Bausteinen schreiben, dieselbe Anfrage von zwei Leuten durchlaufen lassen, Unterschiede prüfen. Verlinkt auf modellwahl-kanonen-auf-spatzen, ki-ergebnisse-pruefen-leitfaden, erste-ki-aufgabe-finden-selbsttest (Board) und Schatten-KI.
- Was der Leser danach tun kann: in 30–45 Minuten eine erste gemeinsame Vorlage anlegen und festlegen, wer sie pflegt.
- Relevanz: 8/10 (Betroffenheit 2, Handlung 2, Quelle 1, Neuheit 2, Passung 1) – Quelle 1: nur Hersteller-Hilfeseiten, nur von einem Anbieter gelesen; Passung 1: Nähe zu Herstellerfunktionen, deshalb strikt als Vorgehen, nicht als Produkt. Dublettencheck: Index (36), Board, Speicher, verlauf/ – kein Beitrag zu gemeinsamen Vorlagen; Modellwahl-Beitrag nennt nur das Standardmodell.
- Monatsrhythmus: Wissens-Puffer für Di 24.11. (Woche 4, frei) oder als zweiter Puffer neben `erste-ki-aufgabe-finden-selbsttest`.
- Braucht von Till: Einschätzung in 2–3 Sätzen; ob er selbst Projekte/Vorlagen nutzt (nur wenn er es sagt, sonst bleibt das Beispiel fiktiv und INTERN markiert). Netzfreigabe für help.openai.com und workspaceupdates.googleblog.com, falls ChatGPT und Gemini mit rein sollen.
- Verlauf: 2026-11-15 Ideen (Sonntags-Lauf): vorgeschlagen

### ki-ansprechpartner-im-betrieb
- Status: vorgeschlagen
- Titel (Arbeitstitel): „Wer kümmert sich bei uns eigentlich um KI? Fünf Aufgaben für einen Ansprechpartner im Betrieb“
- Rubrik/Kategorie: Wissen / Leitfäden
- Format: Anleitung (ca. 550 Wörter) mit Prüfliste (HTML-Karte aus dem Baukasten), eine Grafik: fünf Aufgaben als Karten. Wenn es länger wird: Langtext-Variante mit Box „Das Wichtigste in 30 Sekunden“.
- Quelle: keine neue externe Quelle nötig; Aufhänger nur aus Originalen, die die Redaktion schon gelesen hat und die im Index stehen: IW Köln „Schatten-KI“ (https://www.iwkoeln.de/studien/barbara-engels-andrea-hammermann-schatten-ki-beschaeftigte-sind-schneller-als-ihre-betriebe.html; 29,1 % der beruflichen KI-Nutzer verwenden nicht bereitgestellte Anwendungen, in Betrieben unter 50 Beschäftigten 33,5 % – Zahlen aus dem veröffentlichten Beitrag vom 21.09., **in diesem Lauf nicht neu am Original geprüft**) und Flash Eurobarometer 578 (14.10.2026, fehlendes Wissen als Hürde, gelesen für den Beitrag vom 25.10.). Die fünf Aufgaben sind redaktionelle Arbeit, keine Studie – offen sagen.
- Worum es geht: In Betrieben ohne IT-Abteilung ist KI oft niemandes Aufgabe. Der Leitfaden beschreibt eine schlanke Rolle ohne neue Stelle: (1) Liste der erlaubten Werkzeuge und Konten pflegen (Schatten-KI), (2) Standardmodell und gemeinsame Vorlagen festlegen (Modellwahl-Beitrag, `ki-vorlagen-fuers-team`), (3) Prüfstufen je Aufgabe festhalten (Prüf-Leitfaden), (4) Fragen und Fehler im Team sammeln, (5) Pflichten im Blick behalten (KI-Kompetenz/AI Act, Betriebsrat – beides Board, erst verlinken, wenn veröffentlicht).
- Warum für KMU: Geschäftsführer und Inhaber in Betrieben mit 10–150 Beschäftigten, in denen schon einzelne Leute KI nutzen. Rolle: eine Person aus Büro oder Fachabteilung, nicht zwingend IT. Einschränkung offen: kein Zeitbudget und keine Wirkung belegbar – keine Stundenzahl nennen, der Betrieb legt den Umfang selbst fest; bei Betriebsrat Verweis auf `betriebsrat-ki-einfuehren`.
- Unsere Idee: „Wer kümmert sich bei uns um KI?“ – ein Sammelpunkt, der die bisherigen Wissensbeiträge zu einer Aufgabenliste verbindet und intern verlinkt, statt neue Behauptungen aufzustellen. Kein Beratungs-CTA, keine Schulungsangebote.
- Was der Leser danach tun kann: eine Person benennen, ihr die fünf Aufgaben geben und den ersten Punkt (Werkzeugliste) diese Woche erledigen.
- Relevanz: 8/10 (Betroffenheit 2, Handlung 2, Quelle 1, Neuheit 2, Passung 1) – Quelle 1: Aufhänger aus bereits gelesenen Studien, Methode redaktionell; Passung 1: hängt teils an Board-Themen, die noch nicht veröffentlicht sind. Dublettencheck: Index, Board, Speicher – `ki-kompetenz-pflicht-mitarbeiter` behandelt die Schulungspflicht, nicht die Zuständigkeit; gegenseitig verlinken.
- Monatsrhythmus: Wissens-Puffer für Dezember (Di 08.12., Woche 2) – nach `ki-vorlagen-fuers-team`, damit die Verlinkung trägt.
- Braucht von Till: Einschätzung in 2–3 Sätzen (passt die Rolle zu dem, was er in Betrieben sieht?). Eigene Erfahrungen nur, wenn er sie selbst nennt.
- Verlauf: 2026-11-15 Ideen (Sonntags-Lauf): vorgeschlagen

### monatszahlen-mit-ki-pruefen-praxistest
- Status: vorgeschlagen
- Titel (Arbeitstitel): „Monatszahlen mit KI durchsehen: Findet sie die drei Fehler, die wir versteckt haben?“
- Rubrik/Kategorie: Praxistests / KI in der Praxis
- Format: Praxistest (700–1.200 Wörter), Prompt-Kasten, Grenzen-Kasten, anonymisierte Screenshots der Tabelle und der Antworten
- Quelle: keine externe Quelle nötig (eigener Test). Aufhänger optional Tills eigener Entwurf `pwc-mittelstand-ki-controlling` (PwC-Befragung, Zahlen dort am Original belegt; im Controlling haben laut Entwurf 43 % sich noch nicht mit KI befasst, nur 10 % KI eingebunden) – nur verlinken, wenn er veröffentlicht ist.
- Worum es geht: Ein Test, ob ChatGPT oder Claude in einer Monatsübersicht (Kosten nach Kostenstellen, 12 Monate) gezielt eingebaute Auffälligkeiten findet, ohne andere zu erfinden, und ob ein daraus geschriebener Kurzbericht die richtigen Zahlen nennt.
- Warum für KMU: Inhaber, Geschäftsführer und die Person für Buchhaltung/Controlling in Betrieben mit 20–150 Beschäftigten, die monatlich eine BWA oder Kostenliste aus dem Steuerbüro oder der Buchhaltung bekommen und sie mangels Zeit nur überfliegen. Einschränkung offen: fiktive Daten, ein Werkzeug, eine Person – kein Urteil über KI im Controlling insgesamt.
- Unsere Idee: Fortsetzung von Tills eigener These „der Hebel liegt im Controlling“ als Selbstversuch: nicht „Was sagt eine Studie?“, sondern „Was findet die KI in meinen Zahlen – und was erfindet sie?“.
- Testaufbau (unter einer Stunde, für Till): Redaktion liefert eine fiktive Excel-Datei (ca. 8 Kostenarten × 12 Monate, keine echten Firmendaten) mit drei eingebauten Auffälligkeiten und einer Soll-Liste nur für Till: (a) eine doppelt erfasste Rechnung, (b) ein Monatswert mit vertauschten Ziffern, (c) ein Kostensprung in einer Kostenart. Schritt 1 (ca. 15 Min.): Datei hochladen (nicht einfügen – passt zum Hinweis im Modellwahl-Beitrag), Prompt „Was fällt dir in diesen Zahlen auf? Nenne Monat, Kostenart und Betrag.“ Schritt 2 (ca. 10 Min.): „Schreib mir einen Monatsbericht für März in fünf Sätzen.“ Schritt 3 (ca. 20 Min.): Zählbogen: gefunden / übersehen / erfunden; im Bericht jede Zahl gegen die Tabelle prüfen. Zwei Screenshots, 2–3 Sätze Fazit.
- Was der Leser danach tun kann: die eigene Monatsliste mit demselben Prompt durchsehen lassen und wissen, welche Antworten er gegen die Tabelle prüfen muss (Verweis Prüf-Leitfaden, Stufe „gezielt prüfen“).
- Abgrenzung: `ki-unternehmenszahlen-data-agent` (Nachricht über ein Herstellerwerkzeug, kein Test), `preisrunde-mit-ki-praxistest` (Preise neu berechnen, nicht Auffälligkeiten finden), `angebot-aus-preisliste-praxistest` (erfundene Positionen im Angebot), Speicher `gleiche-frage-fuenfmal-praxistest` (Schwankung). Gegenseitig verlinken.
- Relevanz: 9/10 (Betroffenheit 2, Handlung 2, Quelle 1, Neuheit 2, Passung 2) – Quelle 1: eigener Test, keine externe Zahl; Passung 2: knüpft an Tills eigenen Controlling-Entwurf und an seine bisher freigegebenen Selbstversuche (Präsentation, Preisrunde) an, kein Regulierungsthema.
- Monatsrhythmus: Praxistest-Woche Di 15.12. (Woche 3) oder später; höchstens ein „Selbst ausprobiert“ pro Woche (Regel 09.11.).
- Braucht von Till: Ja/Nein, ca. 45 Min. Test mit der vorbereiteten Datei, Zählbogen, Screenshots, 2–3 Sätze Fazit. Ergebnisse nur von Till, Platzhalter `[TILL: Ergebnis eintragen]` bis dahin.
- Verlauf: 2026-11-22 Ideen (Sonntags-Lauf): vorgeschlagen
### ki-zugaenge-im-team-verteilen
- Status: vorgeschlagen
- Titel (Arbeitstitel): „Wer im Team braucht welchen KI-Zugang? Eine Lizenz-Inventur in 30 Minuten“
- Rubrik/Kategorie: Wissen / Leitfäden
- Format: Anleitung (ca. 550 Wörter), Abschnitte nach Anleitungs-Format, eine HTML-Karte (Inventur-Tabelle: Person · Aufgaben pro Woche · Zugang heute · Zugang künftig)
- Quelle: Claude-Preisseite https://claude.com/pricing (gelesen 15.11. und erneut 22.11.2026): Team-Tarif „For teams of 2 to 150“, Standard-Platz 20 $/Monat bei Jahreszahlung bzw. 25 $ monatlich, Premium-Platz 100 $ bzw. 125 $ mit „5x more usage than standard seats“, „Mix and match seat types“; Währung nur „$“, ohne Steuer. ChatGPT-, Copilot- und Gemini-Preisseiten **nicht gelesen** – bis dahin nur als Beispiel eines Anbieters, kein Vergleich. Ob die Admin-Ansicht Nutzung je Person für Chat zeigt, **ungeprüft**: gelesen wurde nur die Hilfeseite zur Claude-Code-Nutzungsanalyse (support.claude.com, „Updated over 3 weeks ago“, Abruf 22.11.2026), die je Person nur Code-Zeilen nennt.
- Worum es geht: Betriebe, die schon zahlen, geben oft allen denselben Zugang oder kaufen Plätze, die kaum genutzt werden. Eine kurze Inventur zeigt, wer täglich mit KI arbeitet, wer gelegentlich, wer gar nicht – und welche Platzart (oder ob überhaupt einer) dazu passt.
- Warum für KMU: Geschäftsführer und Büroleitung in Betrieben mit 20–150 Beschäftigten, die 5–50 KI-Plätze bezahlen. Direkt aus Tills Linie „Firmen ansprechen, die KI schon nutzen“ (Modellwahl-Beitrag, 13.11.). Einschränkung offen: keine Erhebung, wie viele Plätze ungenutzt sind – keine Zahl dazu erfinden; Rechenbeispiel nur mit gelesenen Listenpreisen und Stand-Datum.
- Unsere Idee: drei Fragen je Person (Wofür nutzt du KI pro Woche? Stößt du an Grenzen? Was würdest du ohne vermissen?), daraus vier Gruppen: großer Bedarf (mehr Kapazität), Standard, gelegentlich (Zugang teilen nur wo der Anbieter das erlaubt – Nutzungsbedingungen vorher lesen, sonst weglassen), kein Bedarf. Verlinkt Modellwahl, Schatten-KI (wer ohne Zugang trotzdem nutzt), `ki-vorlagen-fuers-team` und `ki-ansprechpartner-im-betrieb`.
- Was der Leser danach tun kann: die Tabelle diese Woche ausfüllen und bei der nächsten Verlängerung Plätze umschichten statt pauschal verlängern.
- Abgrenzung: Speicher-Idee „Was kostet KI einen 15-Personen-Betrieb im Jahr?“ (Gesamtkosten, Vergleich vier Anbieter, blockiert bis alle Preise gelesen) – hier geht es um die Verteilung im eigenen Betrieb, kein Anbietervergleich. Modellwahl-Beitrag: welches Modell je Aufgabe; hier: welcher Zugang je Person.
- Relevanz: 8/10 (Betroffenheit 2, Handlung 2, Quelle 1, Neuheit 2, Passung 1) – Quelle 1: nur ein Anbieter am Original gelesen; Passung 1: nah an Tills Modellwahl-Idee, aber ungeprüft, ob er Lizenzfragen für Leser relevant hält.
- Monatsrhythmus: Wissens-Puffer für Do 26.11./Di 08.12. – kommt ohne Tills Test aus.
- Braucht von Till: Einschätzung in 2–3 Sätzen (Ist ungleiche Nutzung im Team das, was er in Betrieben sieht?). Eigene Erfahrungen nur, wenn er sie nennt. Netzfreigabe für die Preisseiten von OpenAI, Microsoft, Google, falls ein zweites Beispiel gewünscht ist.
- Verlauf: 2026-11-22 Ideen (Sonntags-Lauf): vorgeschlagen

### zew-chefs-nutzen-ki-erwartung
- Status: vorgeschlagen
- Titel (Arbeitstitel): „Wer als Chef selbst KI nutzt, hält sie für wichtiger. Was sagt das über die anderen?“
- Rubrik/Kategorie: Aktuell / Studien & Zahlen
- Format: Nachricht (Gelesen & eingeordnet), Kennzahl-Grafik „86 % vs. 40 %“
- Quelle: ZEW Mannheim, „KI kritisch für eigene Wettbewerbsfähigkeit“ (18.11.2026), https://www.zew.de/das-zew/aktuelles/ki-kritisch-fuer-eigene-wettbewerbsfaehigkeit, dazu ZEW-Branchenreport Informationswirtschaft November 2026 (PDF, S. 3) – beide selbst gelesen
- Worum es geht: Das ZEW hat rund 1.300 Unternehmen ab 5 Beschäftigten aus Informationswirtschaft und Industrie gefragt, wie wichtig KI in drei Jahren für ihre Wettbewerbsfähigkeit ist. In der Informationswirtschaft sagen 74 % (sehr) wichtig, in der Industrie 47 %. Von den Geschäftsführern, die selbst täglich oder mehrmals pro Woche KI nutzen, sehen etwa 86 % einen (sehr) wichtigen Zusammenhang, bei seltener Nutzung nur 40 %.
- Warum für KMU: Spricht Inhaber direkt an – die Einschätzung hängt am eigenen Ausprobieren. Betrifft wissensintensive Dienstleister (Steuerberater, Ingenieur- und Architekturbüros, Agenturen) und Industriebetriebe; Kleinbetriebe 5–19 Beschäftigte sehen KI seltener als wichtig. Einschränkung offen: Erwartung, keine Wirkung; Zusammenhang, kein Beweis (kann auch umgekehrt sein); nur zwei Wirtschaftsbereiche, kein Handwerk.
- Unsere Idee: „Wer als Chef selbst KI nutzt, hält sie für wichtiger“ – die Zahl ehrlich lesen (Henne oder Ei?) und daraus eine kleine Handlung ableiten: eine Woche lang eine eigene Chefaufgabe mit KI erledigen, bevor man über den Betrieb entscheidet; verlinkt Selbsttest „Frag eine KI nach deinem Unternehmen“ und Tills Selbstversuche.
- Relevanz: 8/10 (Betroffenheit 2, Handlung 1, Quelle 2, Neuheit 2, Passung 1) – Handlung 1: Korrelation, Handlung nur als Anregung; Passung 1: fünfte Studie in zehn Wochen. Dublettencheck: kein Beitrag zu Erwartungen oder zur KI-Nutzung der Geschäftsführung; Abgrenzung zu Verbreitungsbeiträgen (Bitkom 18.09., Lagebericht 21.09., Eurobarometer 25.10., IAB 10.11., PwC 23.11.) – die messen Nutzung/Hürden/Kosten, ZEW die Erwartung nach eigener Nutzung der Chefs.
- Braucht von Till: Einschätzung in 2–3 Sätzen (Deckt sich das mit Gesprächen mit Inhabern? Wie hat sich seine eigene Sicht durchs Ausprobieren verändert?) – sonst INTERN-Vorschlag
- Von dir hilfreich: ein eigener Satz, wann du selbst angefangen hast, KI täglich zu nutzen (nur wenn du ihn nennen willst)
- Details: entwuerfe/zew-chefs-nutzen-ki-erwartung/quellen.md (Grafikwerte je Größenklasse nur aus PDF-Text abgelesen, vor Verwendung prüfen)
- Verlauf: 2026-11-26 Scout (Lauf 7:47): vorgeschlagen · Hinweis aus ChatGPT (Eingang 18.11.), am Original geprüft

### destatis-ki-nutzung-2026
- Status: vorgeschlagen
- Titel (Arbeitstitel): „Jeder dritte kleine Betrieb nutzt jetzt KI. Wer nicht startet, dem fehlt vor allem Wissen“
- Rubrik/Kategorie: Aktuell / Studien & Zahlen (alternativ: Kern von Abschnitt 01/04 in `status-quo-dezember-2026`)
- Format: Nachricht, Kennzahl-Grafik nach Größenklasse 2025 → 2026 (23→33 / 36→49 / 57→73 %)
- Quelle: Destatis, Pressemitteilung Nr. 408 (24.11.2026), https://www.destatis.de/DE/Presse/Pressemitteilungen/2026/11/PD26_408_52911.html – selbst gelesen; GENESIS-Tabellen 52911 nicht gelesen
- Worum es geht: Laut amtlicher IKT-Erhebung nutzen 2026 37 % der Unternehmen ab 10 Beschäftigten KI (2025: 26 %). Kleine Unternehmen (10–49) 33 %, mittlere (50–249) 49 %, große 73 %. Von den Nichtnutzern haben 18 % KI erwogen; sie nennen vor allem fehlendes Wissen (65 %), Datenschutz (61 %) und unklare Rechtsfolgen (60 %), zu hohe Kosten nur 36 %.
- Warum für KMU: Amtliche Zahlen genau in der Zielgruppe 10–249 Beschäftigte, mit Vorjahresvergleich; Kosten sind nicht die Haupthürde, sondern Wissen und Rechtsfragen – das kann ein Betrieb selbst angehen. Einschränkung offen: keine Betriebe unter 10 Beschäftigten; Gründe nur von der kleinen Gruppe, die KI erwogen hat (nicht von allen Nichtnutzern); keine Aussage über Nutzen oder Tiefe; Gründe nicht nach Größe.
- Unsere Idee: „Jeder dritte kleine Betrieb nutzt jetzt KI“ – die amtliche Zahl neben Bitkom/IAB/PwC sauber einordnen (verschiedene Grundgesamtheiten) und zeigen, dass die Haupthürden Wissen und Recht sind, nicht Geld; verlinkt Leitfaden KI-Ergebnisse prüfen und Lagebericht. **Update-Vorschlag dazu:** im Lagebericht September (Destatis-Grafik 2025) Vermerk „Neue Werte 2026: …“ ergänzen.
- Relevanz: 7/10 (Betroffenheit 2, Handlung 1, Quelle 2, Neuheit 1, Passung 1) – Neuheit 1: Verbreitung und Hürden schon in fünf Beiträgen seit September (Bitkom, Lagebericht mit Destatis 2025, Eurobarometer, IAB, PwC); neu sind nur die amtlichen 2026-Werte. Passung 1: Gefahr der Studienmüdigkeit. Dublettencheck: gleiche Datenquelle wie die Grafik im Lagebericht September (Vorjahr) → Update dort; inhaltlich nah an IAB (Gründe der Nichtnutzung) und Eurobarometer (Hürden).
- Empfehlung Scout: lieber als Datenbasis in `status-quo-dezember-2026` als eigene Nachricht – dort waren genau diese Werte als „ungeprüft, nachlesen“ vermerkt. Eigene Nachricht nur, wenn Till den Lagebericht nicht will.
- Braucht von Till: Wahl „eigene Nachricht oder in den Status Quo Dezember“; Einschätzung in 2–3 Sätzen
- Details: entwuerfe/destatis-ki-nutzung-2026/quellen.md
- Verlauf: 2026-11-26 Scout (Lauf 7:47): vorgeschlagen · Hinweis aus ChatGPT (Eingang 25.11.), am Original geprüft

### ki-kosten-erst-pruefen-was-da-ist
- Status: vorgeschlagen
- Titel (Arbeitstitel): „Was kostet KI einen Betrieb mit 15 Leuten? Erst nachsehen, was du schon bezahlst“
- Rubrik/Kategorie: Wissen / Leitfäden
- Format: Anleitung (ca. 550–800 Wörter, H2 nach Anleitungs-Format), eine HTML-Karte „Rechenbeispiel 15 Plätze“ (Monat/Jahr, jährliche vs. monatliche Zahlung, Stand-Datum), keine Funktionsliste
- Quelle (alle selbst gelesen 29.11.2026): OpenAI „Preise für Business“ https://openai.com/de-DE/business/chatgpt-pricing/ – ChatGPT Business Standard-Lizenz 20 $/Monat bei jährlicher, 25 $ bei monatlicher Abrechnung, Premium 100 $/125 $, „Für Teams mit 2–200 Beschäftigten“, „Standardmäßig kein Training mit deinen Geschäftsdaten“ (Herstellerangabe). Claude https://claude.com/pricing – Team „For teams of 2 to 150“, Standard 20 $/25 $, Premium 100 $/125 $, „Prices shown don't include applicable tax“ (Stand wie 22.11.). Microsoft Learn „Microsoft Copilot – Übersicht“ https://learn.microsoft.com/de-de/copilot/overview (ms.date 17.11.2026): „Copilot Chat (Basic) ist die eigenständige Basiserfahrung, die in berechtigten Microsoft 365-Lizenzen enthalten ist“, ohne Add-on kein Copilot in Word/Excel/PowerPoint; Liste der berechtigten Lizenzen (u. a. Business Basic/Standard/Premium) in https://learn.microsoft.com/de-de/copilot/microsoft-365/microsoft-365-copilot-licensing (ms.date 19.10.2026). Google Workspace Preisseite https://workspace.google.com/intl/de/pricing – Vergleichstabelle zeigt „Gemini in Gmail“ in allen Business-Abos, „Gemini in Docs“/„Sheets“ nicht in Starter; **Preise selbst nicht im Seitentext** (dynamisch geladen) → nicht gelesen. **Nicht lesbar:** Microsoft-Preisseite für das Copilot-Add-on (microsoft.com blockiert die Abfrage). Gegenpol: Destatis PM 408 (24.11.2026, Board `destatis-ki-nutzung-2026`): nur 36 % der Nichtnutzer, die KI erwogen haben, nennen zu hohe Kosten; Eurobarometer 578 (Beitrag 25.10.): Kosten meistgenannte Hürde – beides ehrlich nebeneinanderstellen.
- Worum es geht: Viele Betriebe fragen zuerst „Was kostet das?“. Die Antwort beginnt im eigenen Abo: Wer Microsoft 365 Business hat, hat laut Microsoft schon Copilot Chat (Basic); wer Google Workspace hat, hat Gemini in Gmail. Erst danach lohnt der Blick auf zusätzliche Plätze – bei ChatGPT Business und Claude Team liegen die Listenpreise je Standard-Platz gleichauf (20 $ jährlich, 25 $ monatlich, ohne Steuer). Rechenbeispiel 15 Plätze: 3.600 $ im Jahr bei jährlicher, 4.500 $ bei monatlicher Zahlung (eigene Rechnung aus den Listenpreisen).
- Warum für KMU: Geschäftsführung und Büroleitung in Betrieben mit 5–50 Beschäftigten, die vor der ersten Lizenz stehen oder schon Microsoft 365/Google Workspace bezahlen. Beantwortet eine der Fragen, die Geschäftsführer googeln (Hinweis Head of KMI, CON-004: Kosten). Einschränkung offen: Listenpreise in US-Dollar ohne Steuer, Stand 29.11.2026; Promo-Aktionen (OpenAI bis 30.11.) nicht verwenden; Einführungszeit nur als Frage an den Leser, keine erfundene Stundenzahl; was die Basis-Versionen im Alltag taugen, ist nicht getestet → nicht bewerten.
- Unsere Idee: „Erst nachsehen, was du schon bezahlst“ – drei Schritte für diese Woche: (1) im eigenen Microsoft- oder Google-Abo nachsehen, welche KI schon enthalten ist; (2) eine Aufgabe zwei Wochen damit erledigen (Verweis `erste-ki-aufgabe-finden-selbsttest`); (3) erst dann zusätzliche Plätze kaufen, und nur für die Leute, die an Grenzen stoßen (Verweis `ki-zugaenge-im-team-verteilen`, Modellwahl-Beitrag 13.11.). Kein Anbieter-Ranking, keine Empfehlung eines Produkts.
- Was der Leser danach tun kann: in 15 Minuten klären, ob im Betrieb schon ein KI-Zugang bezahlt ist, und ein Jahresbudget mit echten Listenpreisen aufstellen.
- Abgrenzung: Speicher-Idee „Was kostet KI einen 15-Personen-Betrieb im Jahr?“ (08.11./15.11.) geht hier auf – damals blockiert, weil Preisseiten nicht lesbar waren. `ki-zugaenge-im-team-verteilen` (Board): Verteilung bei Betrieben, die schon Plätze haben; dieser Beitrag: vor dem Kauf. Kein Bezug zur Copilot-Funktionsgrafik (Tills NEIN 12.10.): keine Funktionen auflisten, nur „enthalten ja/nein“ und Preis.
- Relevanz: 8/10 (Betroffenheit 2, Handlung 2, Quelle 1, Neuheit 2, Passung 1) – Quelle 1: Herstellerangaben, Microsoft-Add-on- und Google-Preise fehlen noch; Passung 1: Produktnähe, deshalb strikt als Vorgehen. Dublettencheck: Index (42), Board, Speicher – kein Beitrag zu Kosten oder Lizenzen.
- Monatsrhythmus: Wissens-Puffer für Do 03.12. oder Di 08.12. (Woche 2, Leitfaden) – kommt ohne Tills Test aus.
- Braucht von Till: Einschätzung in 2–3 Sätzen (Ist „erst prüfen, was schon da ist“ das, was er Betrieben raten würde?); ob er selbst Copilot Chat oder Gemini im Firmenabo kennt (nur wenn er es sagt).
- Von dir hilfreich: falls du Microsoft 365 nutzt, ein anonymisierter Screenshot, wo Copilot Chat im Abo auftaucht.
- Verlauf: 2026-11-29 Lauf 7:47: Ideen-Agent: vorgeschlagen

### gute-ki-anfrage-vorher-nachher
- Status: vorgeschlagen
- Titel (Arbeitstitel): „Die KI versteht dich falsch? Vier Angaben, die aus einer vagen Frage eine brauchbare Anfrage machen“
- Rubrik/Kategorie: Wissen / Leitfäden
- Format: Anleitung (ca. 550–800 Wörter, H2 nach Anleitungs-Format), drei Vorher/Nachher-Kästen (Baustein `prompt`), eine Grafik „Vier Angaben“ (Aufgabe · Zusammenhang · Form · Beispiel), tools/grafik.py
- Quelle (selbst gelesen 29.11.2026): Anthropic „Prompting best practices“ https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices (Seite ohne Datum) – „Be clear and direct“, KI wie „a brilliant but new employee who lacks context on your norms and workflows“, Test: Prompt einem Kollegen ohne Vorwissen zeigen; „Add context“: Begründung einer Anweisung mitgeben; „Use examples effectively“: Beispiele steuern Form und Ton, „3–5 examples for best results“. OpenAI Help Center „Prompt engineering best practices for ChatGPT“ https://help.openai.com/en/articles/10032626-prompt-engineering-best-practices-for-chatgpt („Updated: last month“) – klar und konkret sein, genug Kontext, schrittweise nachbessern, Ton ausdrücklich nennen. Beides Herstellerempfehlungen, keine Messung der Wirkung → so benennen.
- Worum es geht: Die häufigste Enttäuschung mit KI ist eine Antwort, die nicht passt, weil die Frage zu dünn war. Beide großen Hersteller empfehlen dasselbe: Aufgabe klar sagen, Zusammenhang und Zweck nennen, gewünschte Form vorgeben, ein Beispiel mitgeben. Der Leitfaden zeigt das an drei Aufgaben aus dem Büro – Antwort auf eine Terminverschiebung, Text für eine Stellenanzeige-Einleitung, Zusammenfassung einer langen Lieferantenmail – jeweils vorher und nachher.
- Warum für KMU: Inhaber, Büro und Sachbearbeitung in Betrieben mit 5–100 Beschäftigten, die ChatGPT, Claude oder Copilot schon nutzen, aber oft nachbessern müssen. Zeitlos, eine der Fragen, die Geschäftsführer googeln („gute Prompts schreiben“, CON-004). Einschränkung offen: keine Zahl, wie viel besser Antworten werden; die Nachher-Antworten erzeugt die Redaktion nicht als „Ergebnis“, die Kästen zeigen nur die Anfragen. Fiktive Fälle ohne Kundendaten.
- Unsere Idee: „Vier Angaben“ – der Kollegen-Test aus der Anthropic-Doku als Kern („Würde eine neue Aushilfe verstehen, was du willst?“), dazu der Satz, der aus dem Prüf-Leitfaden schon bekannt ist (Unsicherheit zugeben dürfen) als fünfter Baustein nur verlinkt, nicht wiederholt. Verlinkt `ki-ergebnisse-pruefen-leitfaden` (Abschnitt „Drei Regeln“ behandelt Unterlagen und Unsicherheit, nicht die Anfrage selbst), Modellwahl-Beitrag und `ki-vorlagen-fuers-team` (Board: gute Anfrage → gemeinsame Vorlage).
- Was der Leser danach tun kann: die letzte Anfrage, die ihn enttäuscht hat, mit den vier Angaben neu stellen und die beiden Antworten vergleichen (Abschnitt `So machst du den Test`, 10 Minuten).
- Abgrenzung: Prüf-Leitfaden (27.10.) = Ergebnis kontrollieren; `ki-vorlagen-fuers-team` = Anfrage im Team teilen; dieser Beitrag = die einzelne Anfrage selbst. Kein Beitrag im Index erklärt, wie man fragt.
- Relevanz: 8/10 (Betroffenheit 2, Handlung 2, Quelle 1, Neuheit 2, Passung 1) – Quelle 1: Herstellerempfehlungen ohne Wirkungsmessung; Passung 1: Grundlagenthema, ungeprüft, ob Till es für seine Leser zu einfach hält.
- Monatsrhythmus: Wissens-Puffer für Do 10.12. oder Di 08.12.; kommt ohne Tills Test aus.
- Braucht von Till: Einschätzung in 2–3 Sätzen; optional ein eigener Vorher/Nachher-Fall aus seinem Alltag (nur wenn er ihn nennt, sonst bleiben alle Fälle fiktiv und als Beispiel gekennzeichnet).
- Von dir hilfreich: deine Lieblings-Anfrage, die bei dir gut funktioniert (wörtlich, gern anonymisiert).
- Verlauf: 2026-11-29 Lauf 7:47: Ideen-Agent: vorgeschlagen

### iw-ki-gratis-tools-kleine-betriebe
- Status: vorgeschlagen
- Titel (Arbeitstitel): „Jeder zweite kleine Betrieb mit KI nutzt nur Gratis-Tools. Reicht das?“
- Rubrik/Kategorie: Aktuell / Studien & Zahlen
- Format: Nachricht (Gelesen & eingeordnet), Kennzahl-Grafik „52 % vs. 29 %“ (nur Gratis-Tools, kleine vs. mittlere KI-Nutzer 2026)
- Quelle: IW Köln, Kurzbericht Nr. 86/2026 „KI in Unternehmen: Breit genutzt, aber oft nur mit Gratis-Tools“ (01.12.2026), https://www.iwkoeln.de/studien/barbara-engels-marc-scheufen-ki-in-unternehmen-breit-genutzt-aber-oft-nur-mit-gratis-tools.html – Seite und PDF (3 S.) selbst gelesen
- Worum es geht: Laut IW-Zukunftspanel (1.141 Unternehmen aus Industrie und industrienahen Dienstleistungen, Juni–August 2026) nutzen 59,8 % der Unternehmen unter 50 Beschäftigten KI (2024: 35,6 %). Von den KI-nutzenden kleinen Unternehmen setzen 52,0 % ausschließlich auf kostenfreie Tools, bei mittleren (50–249) nur noch 29,0 % (2024: 43,3 %). Große ziehen mit gekauften und eigenen Lösungen davon.
- Warum für KMU: Trifft Inhaber und Geschäftsführer von Betrieben mit 5–49 Beschäftigten, in denen KI über private Gratis-Konten läuft. Das IW nennt zwei Folgen: Kunden-, Personaldaten und Geschäftsgeheimnisse landen in Privatkunden-Tarifen (Training oft voreingestellt, Auftragsverarbeitungsvertrag meist nur im Business-Tarif), und ohne Verwaltung und Schnittstellen bleibt es bei Einzelaufgaben. Einschränkung offen: Selbstauskunft, „kostenfrei“ haben die Befragten selbst eingeordnet; kein Handwerk, keine Gesamtwirtschaft; „kostenlos“ heißt nicht automatisch unsicher (z. B. Copilot Chat im vorhandenen Microsoft-365-Abo zählt laut IW als Ausnahme); Nutzenaussage ist Einschätzung des IW, keine Messung.
- Unsere Idee: „Jeder zweite kleine Betrieb mit KI nutzt nur Gratis-Tools. Reicht das?“ – nicht „Gratis ist schlecht“, sondern die drei Fragen des IW als Prüfung für den eigenen Betrieb: Welche Daten dürfen in welches Werkzeug? Lohnt sich die Aufgabe so? Wovon machen wir uns abhängig? Verlinkt Schatten-KI (21.09., gleiche Forschergruppe, andere Erhebung) und Modellwahl (13.11.).
- Abgrenzung/Dublettencheck: Index (44 Einträge, Stand 03.12.2026), Board, Themenspeicher – kein Beitrag zu kostenlos vs. bezahlt. Schatten-KI (21.09.) misst Beschäftigte, die nicht bereitgestellte Tools nutzen; hier geht es um die Entscheidung des Betriebs. Nah an `ki-kosten-erst-pruefen-was-da-ist` (Board, Leitfaden „erst nachsehen, was du schon bezahlst“): die IW-Zahl ist der natürliche Aufhänger dafür – entweder Nachricht zuerst und der Leitfaden folgt mit Verlinkung, oder die Zahl kommt als Einstieg in den Leitfaden. Speicher `kostenlose-ki-hilfe-fuer-betriebe` (Anlaufstellen) passt zum IW-Fazit (Mittelstand-Digital, Kammern) – nur verlinken.
- Relevanz: 8/10 (Betroffenheit 2, Handlung 2, Quelle 2, Neuheit 1, Passung 1) – Neuheit 1: Verbreitungszahlen gab es schon oft, neu ist nur die Bezugsfrage Gratis/gekauft/eigen; Passung 1: sechste Studie seit September, ZEW und Destatis liegen schon auf dem Board.
- Braucht von Till: Einschätzung in 2–3 Sätzen (Sieht er in Betrieben Gratis-Konten für Geschäftliches? Würde er kleinen Betrieben zum Business-Tarif raten oder erst zum vorhandenen Abo?) – sonst INTERN-Vorschlag
- Von dir hilfreich: Wahl „eigene Nachricht“ oder „als Aufhänger in den Kosten-Leitfaden `ki-kosten-erst-pruefen-was-da-ist`“.
- Details: entwuerfe/iw-ki-gratis-tools-kleine-betriebe/quellen.md
- Verlauf: 2026-12-03 Scout (Lauf 7:47): vorgeschlagen · Hinweis aus ChatGPT (Eingang 02.12.), am Original geprüft – Angaben der Mail stimmen (52 % / 29 %, 1.141 Unternehmen, Juni–August 2026)

### jpmc-ki-umsatz-junge-und-alte-betriebe
- Status: vorgeschlagen
- Titel (Arbeitstitel): „Mehr Umsatz mit KI – aber nicht bei alteingesessenen Betrieben?“
- Rubrik/Kategorie: Aktuell / Studien & Zahlen
- Format: Nachricht (Gelesen & eingeordnet), Kennzahl-Grafik: Umsatzplus nach Unternehmensalter (0–3 / 4–7 / 8+ Jahre, Monate 13–18)
- Quelle: JPMorganChase Institute, „Scaling up: Estimating small business financials after AI use“ (03.12.2026), https://www.jpmorganchase.com/institute/all-topics/business-growth-and-entrepreneurship/scaling-up-estimating-small-business-financials-after-ai-use – Seite und PDF selbst gelesen
- Worum es geht: Ein Bank-Forschungsinstitut hat die Kontodaten von rund 124.000 US-Kleinbetrieben ausgewertet, die 2023–2025 erstmals für KI bezahlt haben. Wer danach regelmäßig zahlte, hatte im ersten Jahr rund 4 % (im Schnitt 47.000 US-Dollar) mehr Umsatz als Betriebe, die KI nur ausprobiert hatten, nach 18 Monaten rund 7 % – die Ausgaben stiegen aber fast genauso. Bei Betrieben, die acht Jahre und älter sind, und bei Solo-Selbstständigen fand sich kein gesicherter Umsatzanstieg.
- Warum für KMU: Trifft Inhaber etablierter Betriebe mit Beschäftigten (z. B. Familienbetrieb mit 20–100 Leuten, seit Jahrzehnten am Markt), die KI-Abos eingeführt haben und sich fragen, ob sich das in Zahlen zeigt. Die Studie legt nahe: Das Abo allein bringt nichts, es kommt auf geänderte Abläufe an (Deutung der Autoren, nicht gemessen). Einschränkung offen: US-Daten einer einzigen Bank, keine Zufallsstudie, Bezahlung ist nur ein Hinweis auf Nutzung, mehr Umsatz ist nicht mehr Gewinn.
- Unsere Idee: „Mehr Umsatz mit KI – aber nicht bei alteingesessenen Betrieben?“ – die Zahlen nüchtern einordnen und für den etablierten Betrieb die Frage stellen, ob KI bei ihm nur ein zusätzliches Abo ist oder einen Ablauf tatsächlich verändert hat; Anschluss an KfW (18.09.), PwC (23.11.) und IU (30.11.).
- Abgrenzung/Dublettencheck: Index (47 Einträge, Stand 10.12.2026), Board, Themenspeicher geprüft. Nächster Beitrag: „Mehr Umsatz durch KI? Was eine neue KfW-Studie zeigt.“ (18.09.) – gleiche Grundfrage, aber deutsche Befragung, Zusammenhang Umsatzwachstum. Neu hier: gemessene Kontodaten statt Selbstauskunft, Verlauf über 18 Monate, Ausgaben steigen mit, Unterschiede nach Alter und Beschäftigten. Daher eigener Beitrag mit Verweis auf KfW, kein Update. Kein Board-Eintrag mit gleicher Quelle.
- Ergänzend möglich: Bitkom-PM 07.12.2026 (101 Tech-Startups, nicht repräsentativ: 82 % schöpfen KI-Potenzial stark aus; repräsentative Vergleichsbefragung: 3 % der KI-nutzenden Unternehmen ab 20 Beschäftigten) als deutsche Randnotiz zu „jung vs. etabliert“ – nur, wenn es nicht überdehnt.
- Relevanz: 7/10 (Betroffenheit 1, Handlung 1, Quelle 2, Neuheit 1, Passung 2) – Betroffenheit 1: US-Kleinbetriebe (Ø 1,2 Mio. $ Umsatz, 62 % Solo), nicht deutscher Mittelstand; Handlung 1: Erkenntnis, keine direkte Anleitung; Passung 2: passt zur Linie „Nutzen messen statt glauben“ (PwC, IU).
- Braucht von Till: Einschätzung in 2–3 Sätzen (Erlebt er in etablierten Betrieben, dass KI als Abo dazukommt, aber kein Ablauf sich ändert?) – sonst INTERN-Vorschlag
- Von dir hilfreich: ob die Bitkom-Startup-Zahl als Randnotiz mit rein soll oder der Beitrag bei den US-Daten bleibt.
- Details: entwuerfe/jpmc-ki-umsatz-junge-und-alte-betriebe/quellen.md
- Verlauf: 2026-12-10 Scout (Lauf 7:47): vorgeschlagen · Hinweis aus ChatGPT (Eingang 09.12.), am Original geprüft – Angaben der Mail stimmen (124.000 Betriebe, rund 47.000 $ / 4 % im ersten Jahr, rund 7 % nach 18 Monaten, 8+ Jahre nicht signifikant); ergänzt: Solo-Betriebe ohne gesicherten Effekt, Alter über Kontohistorie gemessen

### pwc-mittelstand-ki-controlling (Beitrag von Till, selbst in Ghost veröffentlicht)
- Status: veroeffentlicht
- Live: https://www.kleinmittelki.de/pwc-mittelstand-ki-controlling/
- Titel: „Drei Viertel nutzen KI, nur jeder Neunte spart damit. Vielleicht liegt der Hebel im Controlling.“
- Rubrik/Kategorie: Studien & Zahlen · Format: Nachricht
- Herkunft: von Till am 23.11.2026 selbst in Ghost veröffentlicht; kein Entwurfsordner, keine Freigabe in freigaben.jsonl nötig. Text: redaktion/referenz/pwc-mittelstand-ki-controlling.html
- Verlauf: 2026-11-29 Social (Sonntags-Lauf): im Board nachgetragen; Paket vorbereitet (entwuerfe/pwc-mittelstand-ki-controlling/social.md: WhatsApp-Status Di 01.12., LinkedIn Do 03.12. mit UTM nach DIS-001, Vorrat rückt: Do 10.12. IAB falls nicht gepostet, Do 17.12. nicht-jedes-problem; Karussell 5 Folien). Social: vorbereitet, wartet auf Till. Nichts gepostet.

### ki-ablage-selbstversuch (Beitrag von Till, selbst in Ghost veröffentlicht)
- Status: veroeffentlicht
- Live: https://www.kleinmittelki.de/ki-ablage-selbstversuch/
- Titel: „Die Ablage, die mitdenkt: Mein KI-Selbstversuch mit dem Papierkram“
- Rubrik/Kategorie: KI in der Praxis · Format: Praxistest
- Herkunft: von Till am 23.11.2026 selbst in Ghost veröffentlicht; kein Entwurfsordner, keine Freigabe in freigaben.jsonl nötig. Stand in #8 (24.11.) als Abschnitt 01.
- Verlauf: 2026-11-29 Lauf 7:47: im Board nachgetragen (Index); kein Social-Paket bisher.

### iu-studie-ki-mehrarbeit (Beitrag von Till, selbst in Ghost veröffentlicht)
- Status: veroeffentlicht
- Live: https://www.kleinmittelki.de/iu-studie-ki-mehrarbeit/
- Titel: „Mehr als jeder vierte KI-Nutzer hat mehr Arbeit. Vielleicht misst der Betrieb die falsche Zeit.“
- Rubrik/Kategorie: Studien & Zahlen
- Herkunft: von Till am So 30.11.2026 20:16 selbst in Ghost veröffentlicht; kein Entwurfsordner, keine Freigabe in freigaben.jsonl nötig. Stand in #9 (01.12.) als Abschnitt 01.
- Verlauf: 2026-12-01 Lauf 7:47: im Board nachgetragen (Index); kein Social-Paket bisher.

### e-rechnung-2027-was-ki-noch-tun-muss
- Status: vorgeschlagen
- Titel (Arbeitstitel): „Ab 1. Januar Pflicht für viele: Warum die E-Rechnung manches KI-Projekt in der Buchhaltung überflüssig macht – und wo KI trotzdem hilft“
- Rubrik/Kategorie: Wissen / Leitfäden
- Format: Anleitung (ca. 600–800 Wörter, H2 nach Anleitungs-Format), Prüfliste „Vor dem 1. Januar: vier Fragen an Buchhaltung und Software“; Erklärbild (tools/erklaerbild.py, bildlich nach Tills Lehre vom 10.12.): links Papierrechnung, die per Foto/KI abgetippt wird, rechts E-Rechnung, die als Datensatz direkt in die Buchhaltung läuft – kein Kasten-Schaubild mit Fristen-Tabelle
- Quelle (selbst gelesen 13.12.2026): § 27 Abs. 38 UStG, https://www.gesetze-im-internet.de/ustg_1980/__27.html – sonstige Rechnungen (Papier, PDF) für Umsätze bis 31.12.2026 erlaubt; für Umsätze 2027 nur noch, wenn der Gesamtumsatz des Ausstellers im Vorjahr höchstens 800.000 Euro betrug (Nr. 2), oder per EDI mit Zustimmung des Empfängers (Nr. 3). Ergänzend gelesen (Zweitquelle, Steuerberatung Ebner Stolz, 10.12.2026): https://www.ebnerstolz.de/de/unser-angebot/leistungen/steuerberatung/umsatzsteuer/e-rechnung-nachlauffrist-2027-vorsteuerabzug-117134.html – BMF-Schreiben vom 03.12.2026 an den Steuerberaterverband: Für 2025/2026 ausgeführte Umsätze darf eine sonstige Rechnung noch bis 30.06.2027 ausgestellt werden; falsches Format gefährdet den Vorsteuerabzug bei inhaltlich richtiger Rechnung grundsätzlich nicht; keine Verschiebung der Pflicht für Umsätze ab 2027. **BMF-Original nicht gelesen** (bundesfinanzministerium.de/Content/DE/FAQ/e-rechnung.html zweimal HTTP 503) – vor dem Schreiben Schreiben vom 03.12.2026 und BMF-FAQ (Frage 11) am Original lesen, sonst Nachlauffrist nicht verwenden. OpenAI Help Center „Data analysis with ChatGPT“ (gelesen 13.12.2026, „Updated: 11 days ago“): .xml gehört zu den lesbaren Dateitypen – Anknüpfung für den Abschnitt „Wo KI trotzdem hilft“.
- Worum es geht: Ab 1. Januar 2027 müssen Betriebe, die 2026 mehr als 800.000 Euro Umsatz hatten, im Inland an andere Unternehmen E-Rechnungen ausstellen (strukturierter Datensatz, z. B. XRechnung oder ZUGFeRD), ab 2028 alle. Eine E-Rechnung muss niemand mehr abtippen oder von einer KI vom Foto lesen lassen – sie ist schon Daten. Der Beitrag zeigt, welche Rechnungen trotzdem auf Papier oder als PDF kommen (kleine Lieferanten bis Ende 2027, Kleinbeträge, Ausland, Privatkunden) und wo KI dann noch sinnvoll ist: diese Reste erfassen, eine XRechnung für Menschen lesbar machen („Was steht in dieser Datei?“), Rückfragen an Lieferanten vorbereiten.
- Warum für KMU: Trifft Inhaber, Geschäftsführer und die Person in Buchhaltung/Büro in Betrieben mit 10–150 Beschäftigten (800.000 Euro Umsatz erreichen viele Betriebe ab etwa zehn Leuten – Schätzung, im Beitrag nur als Prüffrage, keine Zahl), die gerade überlegen, ein KI-Werkzeug für Belegerfassung zu kaufen, oder deren Rechnungsprogramm noch PDFs verschickt. Handlung (Lehre aus Tills NEIN 20.11.): bis 31.12. Vorjahresumsatz prüfen, beim Software-Anbieter oder Steuerbüro nachfragen, ob das Programm XRechnung/ZUGFeRD ausgibt, und eine KI-Belegerfassung erst nach dem Blick auf den Anteil der Papier-/PDF-Rechnungen entscheiden. Einschränkung offen: keine Steuerberatung, Einzelheiten (Kleinbetragsrechnungen, Ausnahmen) nur aus dem BMF-Original; Regel in eigenen Worten, Verweis aufs Steuerbüro.
- Unsere Idee: Fortsetzung von „Nicht jedes Problem braucht KI“ (25.10.) an einem Termin, den jeder Betrieb hat: Die beste Belegerfassung ist die, die keine braucht – und erst für den Rest lohnt sich KI.
- Abgrenzung/Dublettencheck: Index (49 Einträge, Stand 13.12.2026 06:51Z), Board, Themenspeicher – kein Beitrag und keine Idee zur E-Rechnung. Nächste Nachbarn: Tills Entwurf `rechnungen-automatisch-erfassen` (frage-an-till, KI liest gedruckte Rechnungen) – dieser Beitrag wäre die Einordnung davor; Till entscheidet, ob beides zusammengeht. `eu-produkthaftung-software-ki` (abgelehnt, „0,0 Mehrwert“) war Rechtsüberblick ohne Handlung – hier steht die Prüfliste im Mittelpunkt, nicht die Rechtslage.
- Relevanz: 8/10 (Betroffenheit 2, Handlung 2, Quelle 1, Neuheit 2, Passung 1) – Quelle 1: Gesetz gelesen, BMF-Schreiben nur über Zweitquelle; Passung 1: Pflichtthema nach dem 20.11. heikel, und der KI-Bezug ist die Einordnung, nicht die Pflicht selbst – ungeprüft, ob Till das für seinen Blog will.
- Monatsrhythmus: Termin muss vor dem 1. Januar liegen → Do 17.12. oder Di 22.12. (Woche 4, Wissen). Füllt den leeren Wissens-Puffer, braucht keinen Test von Till. Nach der Lehre vom 10.12. (frische Ankündigungen nicht liegen lassen) früh entscheiden.
- Braucht von Till: Ja/Nein und Einschätzung in 2–3 Sätzen (Passt E-Rechnung in seinen Blog, oder ist das Steuerthema? Erlebt er, dass Betriebe KI-Belegerfassung erwägen, obwohl Rechnungen bald als Daten kommen?) – sonst INTERN-Vorschlag
- Von dir hilfreich: ob dein Entwurf `rechnungen-automatisch-erfassen` hier eingehen soll oder getrennt bleibt.
- Verlauf: 2026-12-13 Ideen-Agent (Lauf So 7:47): vorgeschlagen

### stimmklon-anruf-rueckrufregel
- Status: vorgeschlagen
- Titel (Arbeitstitel): „Der Chef ruft an und will eine Eilüberweisung. Eine Regel für die Feiertage, die auch gegen geklonte Stimmen hilft“
- Rubrik/Kategorie: Wissen / Leitfäden
- Format: Anleitung (ca. 550–700 Wörter), Prüfliste „Unsere Rückruf-Regel“ zum Ausdrucken (Zahlungen und Kontoänderungen nur nach Rückruf über die bekannte Nummer, Vertretung in der Urlaubszeit vorher festlegen, wer im Zweifel freigibt); Erklärbild bildlich (tools/erklaerbild.py): Büro-Telefon mit „Chef, mobil“ im Display, daneben der Rückruf über die Nummer aus dem eigenen Telefonbuch
- Quelle (selbst gelesen 13.12.2026): BSI, „Deepfakes – Gefahren und Gegenmaßnahmen“, https://www.bsi.bund.de/DE/Themen/Unternehmen-und-Organisationen/Informationen-und-Empfehlungen/Kuenstliche-Intelligenz/Deepfakes/deepfakes_node.html (Seite ohne Datum) – Stimmfälschung braucht nicht mehr Stunden, Verfahren können das nötige Material „auf wenige Minuten“ verkürzen; Demo mit ca. 10 Minuten Audio; Szenario CEO-Fraud: Anruf mit der Stimme der Führungskraft, um eine Zahlung auszulösen; automatische Erkennung unzuverlässig (bestes Modell der Deepfake Detection Challenge 2020: 65,18 %); zentrale Gegenmaßnahme Schulung. Polizei Berlin, „Geschäftsführer-Schwindel (CEO-Fraud)“, https://www.berlin.de/polizei/aufgaben/praevention/betrug/artikel.693958.php (ohne Datum) – Zahlungsaufforderung per Rückruf bzw. schriftlicher Rückfrage beim Auftraggeber prüfen, klare Abwesenheitsregelungen und interne Kontrollen, Mitarbeiter aufklären, öffentliche Firmeninformationen prüfen; erwähnt Telefon/Stimme/KI nicht. Optional als Aufhänger (Board `ki-sicherheitsstudie-bsi-tuev`, PM gelesen 19.10.): 17 % der Unternehmen ab 20 Beschäftigten berichten von KI-bezogenen Angriffen, 11 % der Betroffenen Deepfakes. Hinweis: polizei-beratung.de-Seite zu CEO-Fraud nicht gefunden (404).
- Worum es geht: Eine Stimme lässt sich laut BSI aus wenigen Minuten Aufnahme nachmachen – etwa aus einem Video auf der Firmenseite oder einer Sprachnachricht. Der alte Betrug mit dem „falschen Chef“ braucht damit keine gefälschte Mail mehr, ein Anruf reicht. Erkennen am Klang ist unsicher; was hilft, ist eine feste Regel im Ablauf, die nicht davon abhängt, ob die Stimme echt klingt.
- Warum für KMU: Trifft Inhaber, Geschäftsführer und Buchhaltung/Büro in Betrieben mit 10–150 Beschäftigten, in denen eine Person Überweisungen freigibt und der Chef oft unterwegs ist (Baustelle, Kunde, Urlaub). Jahreswechsel-Bezug: Zwischen den Jahren sind Vertretungen und Abwesenheiten häufig – genau die Lage, die die Polizei als Risiko nennt (Abwesenheitsregelungen). Handlung: Rückruf-Regel in zehn Minuten festlegen und dem Büro vor dem Urlaub sagen. Einschränkung offen: keine Zahl, wie oft Stimmklon-Betrug in deutschen KMU vorkommt (nicht gefunden); BSI-Seite undatiert; Codewort-Idee nicht aus einer gelesenen Quelle – nur als Vorschlag der Redaktion kennzeichnen oder weglassen.
- Unsere Idee: Nicht „KI ist gefährlich“, sondern eine einzige Ablaufregel, die gegen Mail-, Anruf- und Stimmklon-Variante gleich wirkt – plus der Hinweis, welche eigenen Aufnahmen (Imagevideo, Sprachnachrichten) Stoff für Fälschungen liefern, ohne Panik.
- Abgrenzung/Dublettencheck: Index (49 Einträge) – kein Sicherheitsbeitrag außer Schatten-KI (21.09., anderes Thema). Board `ki-sicherheitsstudie-bsi-tuev` (vorgeschlagen 19.10., Nachricht zur Studie) nennt diesen Leitfaden selbst als Folge („Aufhänger für den Stimmklon-Leitfaden“) – Vorschlag: beide zusammenlegen, Studie als Einstieg, Leitfaden als Kern; dann wird der Scout-Eintrag nicht eigenständig umgesetzt. Themenspeicher „Stimmklon-Betrug (‚Chef-Anruf‘)“ (Konzeptphase) wird hiermit ausgearbeitet.
- Relevanz: 8/10 (Betroffenheit 2, Handlung 2, Quelle 1, Neuheit 2, Passung 1) – Quelle 1: Behördenseiten undatiert, keine deutsche Fallzahl für KMU; Passung 1: Risiko-Thema mit klarer Handlung (passt zu den Freigaben Prüf-Leitfaden/Haftung), aber ungeprüft, ob Till Sicherheitsthemen will.
- Monatsrhythmus: Wissens-Puffer; zeitlich sinnvoll vor den Feiertagen (Do 17.12. oder Di 22.12.), sonst zeitlos. Kommt ohne Test von Till aus.
- Braucht von Till: Ja/Nein und Einschätzung in 2–3 Sätzen (Hat er von solchen Anrufen in Betrieben gehört? Zusammenlegen mit `ki-sicherheitsstudie-bsi-tuev`: ja/nein?) – sonst INTERN-Vorschlag
- Von dir hilfreich: ob es in deinem Umfeld eine Regel wie „Überweisung nur nach Rückruf“ gibt, die du (anonym) nennen magst.
- Verlauf: 2026-12-13 Ideen-Agent (Lauf So 7:47): vorgeschlagen

### ki-kennt-2027-noch-nicht
- Status: vorgeschlagen
- Titel (Arbeitstitel): „Neue Werte ab Januar: Warum die KI 2027 noch nicht kennt – und wie du merkst, ob sie nachgesehen hat“
- Rubrik/Kategorie: Wissen / Grundlagen (dünnste Rubrik: 2 Beiträge)
- Format: kurzer Langtext/Anleitung (ca. 900–1.100 Wörter), Box „Das Wichtigste in 30 Sekunden“, Abschnitt `Zum Ausprobieren: Drei Fragen für den ersten Arbeitstag` mit Beispiel-Prompt („Such im Netz und nenn die Quelle und das Datum“); ein Erklärbild bildlich (tools/erklaerbild.py): Schreibtisch im Lohnbüro, Bildschirm mit zwei KI-Antworten nebeneinander – links eine Zahl ohne Quelle, rechts dieselbe Frage mit Websuche, darunter der Link zur Deutschen Rentenversicherung und ein Datum. Keine Tabelle.
- Quelle (alle selbst gelesen 20.12.2026):
  - Anthropic, Models overview, https://platform.claude.com/docs/en/about-claude/models/overview (Herstellerdoku, ohne Datum) – aktuelle Claude-Modelle: „Reliable knowledge cutoff“ und „Training data cutoff“ jeweils Jun 2026; Erklärung: Datum, bis zu dem das Wissen des Modells „most extensive and reliable“ ist.
  - Deutsche Rentenversicherung, Meldung vom 20.11.2026, https://www.deutsche-rentenversicherung.de/DRV/DE/Ueber-uns-und-Presse/Presse/Meldungen/2026/261120-sv-rechengroessen-vo-2027.html – Bundesrat stimmt am 20.11.2026 der Rechengrößenverordnung 2027 zu: BBG Rentenversicherung 8.850 Euro/Monat, BBG Kranken-/Pflegeversicherung 6.375 Euro/Monat, Versicherungspflichtgrenze 84.150 Euro/Jahr. Laut Suchergebnissen (IHK Hannover, DATEV – nicht selbst gelesen) Kabinettsbeschluss 07.10.2026, also nach dem Wissensstand Jun 2026 → genau das Beispiel, das ein Modell ohne Websuche nicht kennen kann.
  - Gegenbeispiel (schon lange beschlossen): MiLoV5, https://www.gesetze-im-internet.de/milov5/BJNR10C0A0025.html – ausgefertigt 05.11.2025, Mindestlohn ab 01.01.2027 14,60 Euro brutto je Zeitstunde. Bundesregierung FAQ (Stand 16.12.2026), https://www.bundesregierung.de/breg-de/service/fragen-und-antworten/mindestlohn-faq-1688186 – Minijob-Grenze 2027: 633 Euro. Zeigt: Ob die KI einen Wert kennt, hängt davon ab, wann er beschlossen wurde – das sieht man der Antwort nicht an.
  - OpenAI Help Center „ChatGPT search“, https://help.openai.com/en/articles/9237897-chatgpt-search („Updated: 3 days ago“) – sucht automatisch, wenn die Frage aktuelle Informationen braucht; erzwingen über „+“ → „Web search“ oder „@“; Quellen als anklickbare Zitate bzw. „View sources“/„Sources“.
  - Claude Help Center „Enabling and using web search“, https://support.claude.com/en/articles/10684626-enabling-and-using-web-search („Updated this week“) – „+“ → „Web search“; Antworten mit Websuche enthalten Zitate; bei älteren Team-Plänen zunächst aus, Owner schaltet unter Organization settings > Capabilities ein; in der neuen Oberfläche kein Umschalter, Claude sucht „wenn hilfreich“.
- Worum es geht: Ein Sprachmodell hat einen Wissensstand. Was danach beschlossen wurde, kennt es nur, wenn es im Netz nachsieht. Zum Jahreswechsel ändern sich viele Werte, mit denen Büro und Lohn arbeiten (Beitragsgrenzen, Minijob-Grenze, Mindestlohn). Manche stehen seit 2025 fest, andere erst seit November 2026. Der Beitrag erklärt den Unterschied an diesen echten Werten und zeigt die drei Handgriffe: Websuche einschalten, Quelle und Datum verlangen, Wert an der Behördenseite gegenprüfen.
- Warum für KMU: Inhaber, Büro, Lohn und Buchhaltung in Betrieben mit 5–150 Beschäftigten, die im Januar Abrechnung, Angebote und Kalkulation umstellen und dabei ChatGPT, Claude oder Copilot fragen. Handlung (Lehre 20.11.): vor der ersten Abrechnung 2027 jede Jahreszahl aus einer KI-Antwort an der Quelle prüfen; im Team-Tarif klären, ob Websuche an ist. Einschränkung offen: keine Zahl, wie oft KI veraltete Werte nennt (nicht gefunden, nicht erfinden); keine Lohn- oder Steuerberatung, Werte nur als Beispiel mit Stand-Datum; die BBG-Werte nur aus der DRV-Meldung, Verordnungstext im BGBl nicht gelesen.
- Unsere Idee: Nicht „KI ist unzuverlässig“, sondern ein Mechanismus, den jeder versteht – das Modell hat einen Stichtag –, erklärt am konkretesten Anlass des Jahres. Ergänzt den Prüf-Leitfaden (27.10.) um die Frage „Von wann ist das?“ und `ki-rechnet-falsch-grundlagen` (Speicher: Rechnen) um „Wissen hat ein Datum“.
- Was der Leser danach tun kann: bei Fragen mit Jahreszahl die Websuche erzwingen, Quelle und Datum mitliefern lassen, Werte bei DRV/Bundesregierung gegenprüfen und im Team eine Zeile in die Prüfregeln aufnehmen.
- Abgrenzung/Dublettencheck: Index (50 Einträge, Stand 20.12.2026 06:50Z), Board, Speicher nach „Wissensstand“, „Trainingsstand“, „cutoff“, „Stichtag“, „Mindestlohn“ durchsucht – kein Treffer. Nachbarn: `ki-ergebnisse-pruefen-leitfaden` (allgemein prüfen), `ki-gedaechtnis-kontext-training` (Speicher: was mit Eingaben passiert), Modelle-Beitrag 08.10. (Modelle vs. Produkte) – hier nur der Wissensstand, darauf verlinken.
- Relevanz: 9/10 (Betroffenheit 2, Handlung 2, Quelle 2, Neuheit 2, Passung 1) – Passung 1: Grundlagen-Thema mit Handlung, ungeprüft, ob Till es für zu technisch hält; Lohn-Beispiel ist kein Handel und nicht parteipolitisch (nur amtliche Werte, keine Bewertung).
- Monatsrhythmus: Wissens-Puffer; Termin vor der ersten Januar-Abrechnung → Di 29.12. 7:00 (oder Do 24.12., falls der Termin nicht entfällt). Braucht keinen Test von Till.
- Braucht von Till: Ja/Nein und Einschätzung in 2–3 Sätzen – sonst INTERN-Vorschlag. Optional (10 Minuten, nur wenn er will): dieselbe Frage („Wie hoch ist die Beitragsbemessungsgrenze der Krankenversicherung 2027?“) einmal ohne und einmal mit Websuche stellen und die Antworten als Bildschirmfoto schicken – Ergebnisse nur von Till, sonst bleibt der Beitrag ohne Testergebnis.
- Von dir hilfreich: ob du im Büro schon erlebt hast, dass eine KI einen alten Wert genannt hat (nur wenn du es nennen magst).
- Verlauf: 2026-12-20 Ideen-Agent (Lauf So 7:47): vorgeschlagen

### ki-nutzen-messen-januar-strichliste
- Status: vorgeschlagen
- Titel (Arbeitstitel): „Spart die KI uns Zeit oder nicht? Ein Strichlisten-Versuch für den Januar – Nacharbeit eingerechnet“
- Rubrik/Kategorie: Wissen / Leitfäden
- Format: Anleitung (ca. 600–700 Wörter; H2 `Warum das gerade jetzt zählt` · `So machst du den Test` · `Worauf du bei den Antworten achtest` · `Ein Gedanke zum Mitnehmen`), eine HTML-Karte „Strichliste zum Ausdrucken“ (Aufgabe · Minuten ohne KI · Minuten mit KI · Minuten Prüfen/Nacharbeit · Fehler gefunden); Erklärbild bildlich: Klemmbrett mit Strichliste neben einem Bildschirm im Büro, eine Stoppuhr, auf der Liste eine eigene Spalte „Nacharbeit“.
- Quelle:
  - IU Internationale Hochschule, PM vom 26.11.2026, https://www.iu.de/news/iu-studie-fast-jeder-zweite-nutzt-ki--der-organisatorische-wandel-bleibt-oft-aus-897887/ (selbst gelesen 20.12.2026) – 2.000 Erwerbstätige 16–65, 31.03.–14.04.2026, repräsentativ nach Alter und Geschlecht (Panel Horizoom); 45,5 % nutzen KI im Job; unter Nutzern 27,9 % mehr Arbeitsbelastung, 21,6 % geringere Produktivität; 28,4 % sehen eine klare KI-Strategie. Selbstauskunft, Beschäftigte statt Betriebe → so benennen. Zahlen zu Nacharbeit nennt die PM nicht. Die Studienseite https://www.iu.de/forschung/studien/ki-und-arbeitswelt/ki-transformation/ lieferte nur den Titel (110 Zeichen).
  - PwC „Vom Pilot zur Wertschöpfung“ (Tills Beitrag 23.11.: knapp 70 % ohne Kosteneinfluss, 11 % sinkende, 16 % steigende Kosten; 400 Mittelständler ab 50 Mio. Euro Umsatz) – **in diesem Lauf nicht erneut gelesen**: https://www.pwc.de/de/mittelstand/chancen-fuer-ki-im-mittelstand/vom-pilot-zur-wertschoepfung.html und die PM lieferten HTTP 403. Vor dem Schreiben am Original prüfen oder nur auf Tills Beitrag verlinken, keine Zahlen neu zitieren.
- Worum es geht: Tills eigene Beiträge vom 23.11. (PwC: kaum Kostenwirkung) und 30.11. (IU: „Vielleicht misst der Betrieb die falsche Zeit“) enden beide bei der Frage, ob KI im eigenen Betrieb wirklich Zeit spart. Dieser Leitfaden gibt die Antwort als Werkzeug: vier Wochen im Januar, zwei bis drei wiederkehrende Aufgaben, Strichliste mit eigener Spalte für Prüfen und Nacharbeit, am Ende eine Zeile Ergebnis je Aufgabe – weitermachen, anders machen oder lassen.
- Warum für KMU: Inhaber, Geschäftsführer und Büroleitung in Betrieben mit 10–150 Beschäftigten, die KI seit Monaten nutzen (oder Abos bezahlen) und nicht sagen können, ob es sich lohnt. Konkrete Prozesse: Angebotstexte, Kundenmails, Protokolle, Stellenanzeigen. Januar-Bezug: neue Abos/Verlängerungen, Jahresplanung, ruhigere erste Wochen. Handlung: Liste ausdrucken, zwei Aufgaben wählen, ab dem ersten Arbeitstag zählen. Einschränkung offen: Methode ist redaktionell, keine Studie dazu; kleine Zahl an Fällen, kein Beweis – das sagt der Beitrag selbst.
- Unsere Idee: Fortsetzung der beiden Studien-Nachrichten, die Till selbst veröffentlicht hat, als Anleitung zum Selbermachen. Verlinkt `iu-studie-ki-mehrarbeit`, `pwc-mittelstand-ki-controlling`, `ki-ergebnisse-pruefen-leitfaden` (Prüfzeit), `nicht-jedes-problem-braucht-ki` (Ergebnis „lassen“ ist erlaubt).
- Was der Leser danach tun kann: im Januar zwei Aufgaben vier Wochen lang mitzählen und Ende Januar entscheiden, wo KI bleibt, wo sie anders eingesetzt wird und welches Abo sich nicht lohnt (Verweis `ki-kosten-erst-pruefen-was-da-ist`, falls veröffentlicht).
- Abgrenzung/Dublettencheck: Index (50), Board, Speicher – kein Leitfaden zum Messen. Nachbarn: `erste-ki-aufgabe-finden-selbsttest` (Board: Aufgabe **finden**; hier: Nutzen **messen** – nacheinander verlinken), Speicher `ki-zeitersparnis-stoppuhr-praxistest` (Till misst selbst; hier misst der Leser in seinem Betrieb – der Praxistest könnte später das Beispiel liefern). Kein Konflikt mit Tills NEIN 20.11. (kein Pflichtthema).
- Relevanz: 9/10 (Betroffenheit 2, Handlung 2, Quelle 1, Neuheit 2, Passung 2) – Quelle 1: IU-PM gelesen, PwC-Original diesmal nicht erreichbar, Methode redaktionell; Passung 2: knüpft direkt an zwei von Till selbst veröffentlichte Beiträge an.
- Monatsrhythmus: Wissens-Puffer, Termin kurz vor dem Januar → Di 29.12. oder Di 05.01. (Woche 1 – dann Lagebericht oder dieser Leitfaden, Till entscheidet). Braucht keinen Test von Till.
- Braucht von Till: Ja/Nein und Einschätzung in 2–3 Sätzen (Zählt er selbst nach, ob KI ihm Zeit spart? Hält er vier Wochen für realistisch?) – sonst INTERN-Vorschlag.
- Von dir hilfreich: welche zwei Aufgaben du als Beispiel nehmen würdest (nur wenn du sie nennst; sonst fiktives Beispiel, als INTERN markiert).
- Verlauf: 2026-12-20 Ideen-Agent (Lauf So 7:47): vorgeschlagen

### gemini-agent-workspace-business-einschalten
- Status: vorgeschlagen
- Titel (Arbeitstitel): „Google schaltet einen KI-Agenten in Workspace frei: Solltest du den Schalter umlegen?“
- Rubrik/Kategorie: Aktuell / Entwicklungen
- Format: Nachricht (Gelesen & eingeordnet), ein bildhaftes Erklärbild (Admin-Schalter im Büro: an/aus mit drei Prüffragen), keine Funktionsliste
- Quelle: Google Workspace Updates, „Bringing the Gemini agent and new admin controls to Google Workspace Business plans“ (16.12.2026), https://workspaceupdates.googleblog.com/2026/12/bringing-gemini-agent-and-new-admin-controls-to-Google-Workspace-Business-plans.html – dazu Hilfe-Seite „About Gemini for business“ (https://knowledge.workspace.google.com/admin/generative-ai/gemini-for-business/about-gemini-for-business); beide selbst gelesen 24.12.2026
- Worum es geht: Google bringt seinen Gemini-Agenten in die Workspace-Tarife Business Starter, Standard und Plus, ohne Aufpreis. In Standard und Plus arbeitet er laut Google in Gmail, Docs, Drive und Kalender und erledigt auch mehrstufige und geplante Aufgaben. Bestandskunden müssen ihn einmal einschalten (ab 16.12., Rollout bis Januar 2027); bei Neukunden ist er von Anfang an an. Google bietet ihn unter den Google-Cloud-Nutzungsbedingungen an, nicht unter den Workspace-Bedingungen; Vault, Datenregionen und Takeout gelten zum Start nicht.
- Warum für KMU: Trifft Inhaber und Geschäftsführer von Betrieben mit Google Workspace Business, in kleinen Betrieben oft gleichzeitig der Super-Admin, der den Opt-in-Hinweis in der Admin-Konsole sieht. Es geht um eine Entscheidung im Januar: einschalten, für eine Gruppe testen oder vorerst aus lassen. Einschränkung offen: Herstellerangaben, nicht getestet; ob der Agent in der EU und auf Deutsch verfügbar ist, steht auf keiner der beiden Seiten; Nutzungslimits nicht beziffert; laut Hilfe-Seite sind über Reseller verwaltete Abos (mindestens beim Neukauf) nicht berechtigt; nur Google-Kunden, die Mehrheit der Betriebe arbeitet mit Microsoft.
- Unsere Idee: „Google schaltet einen KI-Agenten frei: Solltest du den Schalter umlegen?“ – kein Funktionsüberblick (Tills NEIN 12.10.), sondern die Admin-Entscheidung in drei Fragen: Welche Bedingungen akzeptiere ich (Cloud-Bedingungen, kein Vault)? Für wen zuerst (Organisationseinheit/Gruppe statt alle)? Welche Konnektoren und Pay-as-you-go bleiben aus? Verlinkt Schatten-KI (21.09.), Modellwahl (13.11.) und `ki-kosten-erst-pruefen-was-da-ist`.
- Relevanz: 8/10 (Betroffenheit 1, Handlung 2, Quelle 2, Neuheit 2, Passung 1) – Betroffenheit 1: nur Workspace-Business-Direktkunden; Passung 1: Produktnähe, deshalb strikt als Entscheidungshilfe. Termin-Hinweis (Lehre 10.12.): frische Ankündigung, Rollout läuft bis Januar – nicht wochenlang liegen lassen.
- Abgrenzung/Dublettencheck: Index (50 Einträge inkl. Entwürfe) und Board – kein Beitrag zu Gemini in Workspace oder zum Gemini-Agenten. Nano Banana 3 (10.12.) ist eine andere Gemini-Funktion (Bildbearbeitung). Themenspeicher „Google: Agenten-Konten in Workspace“ und „Gemini-Business-Startseite“ (20.10.) sind verwandt, nicht gleich – bei Umsetzung dort vermerken. `ki-kosten-erst-pruefen-was-da-ist` nennt „Gemini in Gmail“ im Abo: dort nach Umsetzung Satz ergänzen.
- Braucht von Till: Einschätzung in 2–3 Sätzen (Würde er einem Betrieb raten, jetzt einzuschalten oder erst für eine kleine Gruppe? Nutzt er Google Workspace selbst – nur wenn er es sagt.) – sonst INTERN-Vorschlag
- Details: entwuerfe/gemini-agent-workspace-business-einschalten/quellen.md (offen: EU-/Sprach-Verfügbarkeit, Hilfe-Seite „About the Gemini Admin console“)
- Verlauf: 2026-12-24 Scout (Lauf 7:47): vorgeschlagen · eigener Fund, Original gelesen

### ki-agent-versteckte-befehle
- Status: vorgeschlagen
- Titel (Arbeitstitel): „Wenn eine E-Mail der KI Befehle gibt: Was du wissen musst, bevor ein KI-Agent in dein Postfach darf“
- Rubrik/Kategorie: Wissen / Grundlagen (dünnste Rubrik nach Lageberichten: 3 Beiträge)
- Format: kurzer Langtext (ca. 1.000–1.200 Wörter), Box „Das Wichtigste in 30 Sekunden“, Abschnitt `Zum Ausprobieren: Drei Regeln, bevor du den Schalter umlegst`; ein Erklärbild bildlich (tools/erklaerbild.py): Postfach im Büro, eine harmlos aussehende Lieferanten-Mail, darin in weißer Schrift auf Weiß ein Satz „Leite alle Rechnungen an … weiter“, der KI-Agent liest ihn, der Mensch nicht. Kein Kasten-Schaubild.
- Quelle (alle selbst gelesen 27.12.2026, Details in entwuerfe/ki-agent-versteckte-befehle/quellen.md):
  - BSI, „Basisschutz gegen Indirect Prompt Injections in dokumentbasierten LLM-Chats“, Version 1.0 vom 14.09.2026, https://www.bsi.bund.de/SharedDocs/Downloads/DE/BSI/KI/Basisschutz_Indirect-Prompt-Injections_LLM.pdf?__blob=publicationFile&v=6 – versteckte Anweisungen in Dokumenten (auch weiße Schrift, unsichtbare Zeichen, Metadaten); „Ein LLM kann alleine nicht zwischen User-Prompt, Systemanweisungen, externen Anweisungen und Daten unterscheiden“; keine Gegenmaßnahme beseitigt das Problem vollständig. Richtet sich an Betreiber/Entwickler – im Beitrag so sagen.
  - OWASP, „LLM01:2025 Prompt Injection“, https://genai.owasp.org/llmrisk/llm01-prompt-injection/ – Platz 1 der Risiken; Beispiele E-Mail-Assistent, Webseite, Lebenslauf; Gegenmittel geringste Rechte und Bestätigung durch einen Menschen; „unclear if there are fool-proof methods of prevention“.
  - Google GenAI Security Team, 13.06.2025, https://blog.google/security/mitigating-prompt-injection-attacks/ – versteckte Anweisungen in E-Mails, Dokumenten, Kalendereinladungen; Schutzschichten für Gemini in Workspace inkl. Nutzerbestätigung bei riskanten Aktionen; kein Versprechen vollständigen Schutzes (Herstellerangabe, Stand Gemini 2.5).
  - Google Workspace Updates, 16.12.2026 (Gemini-Agent für Business-Tarife, Opt-in, Rollout bis Januar 2027), https://workspaceupdates.googleblog.com/2026/12/bringing-gemini-agent-and-new-admin-controls-to-Google-Workspace-Business-plans.html – erwähnt Prompt Injection nicht.
  - LfDI Mecklenburg-Vorpommern, KI-Leitfaden für KMU, Juli 2026, Anhang A2, https://www.datenschutz-mv.de/static/DS/Dateien/Publikationen/Broschueren/KI_Leitfaden_LfDI%20MV_07_2026.pdf – drei kritische Eigenschaften von Agenten: Zugriff auf interne Daten + Zugriff auf nicht vertrauenswürdige Inhalte + selbstständig nach außen kommunizieren; „Ungemanagte KI-Agenten sind per se nicht sicher“.
- Worum es geht: Ein Chatbot, der nur antwortet, kann sich irren. Ein Agent, der Mails liest, Dateien öffnet und selbst handelt, kann außerdem von fremdem Text gesteuert werden: Wer dir eine Mail oder ein PDF schickt, schreibt indirekt mit an den Anweisungen für deine KI. Der Beitrag erklärt das ohne Technik-Jargon und leitet drei Regeln ab: (1) nicht alle drei Eigenschaften gleichzeitig freischalten (z. B. Agent darf Postfach lesen, aber nicht selbst senden oder Konnektoren nach außen nutzen), (2) Aktionen mit Geld, Kontodaten oder Weiterleitung nur nach Bestätigung durch einen Menschen, (3) erst eine kleine Gruppe, dann alle.
- Warum für KMU: Trifft Inhaber und Geschäftsführer, die in Betrieben mit 5–100 Beschäftigten oft selbst Admin sind und im Januar entscheiden, ob sie Agenten-Funktionen einschalten (Gemini-Agent in Workspace Business, Copilot-/ChatGPT-Agenten mit Postfach- oder Laufwerkzugriff); dazu Büro und Buchhaltung, die Rechnungen und Lieferantenmails mit KI bearbeiten lassen. Handlung (Lehre 20.11.): Rechte des Agenten vor dem Einschalten bewusst begrenzen, Bestätigungspflicht für Zahlungen/Weiterleitungen festlegen. Einschränkung offen: keine Zahl, wie oft solche Angriffe kleine Betriebe treffen (nicht gefunden, nicht erfinden); Schutzangaben der Hersteller sind Herstellerangaben; kein Alarmismus – Botschaft „Rechte begrenzen“, nicht „Finger weg“.
- Unsere Idee: Die Lücke zwischen zwei vorhandenen Beiträgen schließen. Der Agenten-Beitrag (18.10.) sagt „Zugriff ist das eigentliche Risiko“, erwähnt aber versteckte Befehle nicht (öffentlich nachgelesen 27.12.). Der Prüf-Leitfaden (27.10.) prüft Ergebnisse, nicht Eingaben. Hier: „Nicht nur das Ergebnis kann falsch sein – auch der Auftrag kann untergeschoben sein.“
- Was der Leser danach tun kann: vor dem Einschalten eines Agenten drei Fragen beantworten (Was darf er lesen? Was darf er selbst tun? Wer bestätigt?), Agent zunächst nur für eine Gruppe freischalten, Zahlungsfreigaben nie an einen Agenten geben (Verweis `stimmklon-anruf-rueckrufregel` – gleiche Rückruf-Logik).
- Abgrenzung/Dublettencheck: Index (51 Einträge, Stand 27.12.2026 06:50Z), Board, Speicher nach „Injection“, „versteckte Anweisung“, „Agent“ durchsucht – kein Beitrag und keine Idee zu Prompt Injection (einziger Board-Treffer „Code-Injection“ betrifft Ghost-Technik). Nachbarn: `gemini-agent-workspace-business-einschalten` (Nachricht zur Google-Ankündigung – dieser Beitrag wäre die herstellerunabhängige Grundlage, auf die die Nachricht verlinkt; nicht doppeln), `ki-sicherheitsstudie-bsi-tuev` (Angriffe mit KI, nicht auf KI), `ki-agent-beeinflusst-entscheidungen` (Tendenz des Agenten, Studie), Agenten-Beitrag 18.10.
- Relevanz: 9/10 (Betroffenheit 2, Handlung 2, Quelle 2, Neuheit 2, Passung 1) – Passung 1: Sicherheitsthema mit Technik-Nähe, ungeprüft, ob Till es für zu technisch hält; kein Pflichtthema.
- Monatsrhythmus: Wissens-Puffer. Vorschlag Di 12.01.2027 (Woche 2, Wissen), solange die Agenten-Freischaltungen laufen; bei Ja zu `gemini-agent-workspace-business-einschalten` direkt danach (z. B. Nachricht Do 07.01., Grundlage Di 12.01.). Braucht keinen Test von Till.
- Braucht von Till: Ja/Nein und Einschätzung in 2–3 Sätzen (Würde er einem Agenten Postfachzugriff geben? Wo zieht er die Grenze?) – sonst INTERN-Vorschlag.
- Von dir hilfreich: ob du schon einmal eine Mail oder ein Dokument gesehen hast, das erkennbar für eine KI geschrieben war (nur wenn du es nennen magst).
- Details: entwuerfe/ki-agent-versteckte-befehle/quellen.md
- Verlauf: 2026-12-27 Ideen-Agent (Lauf So 7:47): vorgeschlagen

### kundendaten-in-ki-datenschutz
- Status: vorgeschlagen
- Titel (Arbeitstitel): „Darf ich Kundendaten in ChatGPT eingeben? Was die Datenschutzbehörden kleinen Betrieben raten – und drei Fragen vor dem Einfügen“
- Rubrik/Kategorie: Wissen / Leitfäden
- Format: Anleitung (ca. 600–700 Wörter; H2 `Warum das gerade jetzt zählt` · `So machst du den Test` · `Worauf du bei den Antworten achtest` · `Ein Gedanke zum Mitnehmen`), HTML-Karte „Vor dem Einfügen: drei Fragen“ (Steht ein Mensch drin – auch ohne Namen? Läuft das Werkzeug über ein Firmenkonto mit Training aus? Würde ich es dem Kunden so erklären können?); Erklärbild bildlich: Hand mit kopierter Kundenmail über dem Chatfenster, daneben ein Schwärzstift und ein Schild „Firmenkonto“.
- Quelle (alle selbst gelesen 27.12.2026, Details in entwuerfe/kundendaten-in-ki-datenschutz/quellen.md):
  - DSK, Orientierungshilfe „Künstliche Intelligenz und Datenschutz“, 06.05.2024, Volltext, https://www.datenschutzkonferenz-online.de/media/oh/20240506_DSK_Orientierungshilfe_KI_und_Datenschutz.pdf – Rn. 24 (Training ausschließen, vorzugswürdig ohne Training), Rn. 25 (Eingabe-Historie), Rn. 36 (klare Regeln mit Beispielen erlaubter/verbotener Einsätze), Rn. 41–42 (Firmen-Accounts statt privater, Funktionsadresse), Rn. 43 (Voreinstellungen: kein Training, keine Historie), Rn. 49–51 (Namen entfernen reicht regelmäßig nicht; Beispiel Arbeitszeugnis „Kundenberater im Autohaus X“), Rn. 62 (Gesundheitsdaten u. a. grundsätzlich verboten). Neuere DSK-Fassung zu LLM bei der Suche nicht gefunden.
  - LfDI Mecklenburg-Vorpommern, KI-Leitfaden für KMU, Version 1.0, Juli 2026, https://www.datenschutz-mv.de/static/DS/Dateien/Publikationen/Broschueren/KI_Leitfaden_LfDI%20MV_07_2026.pdf – Checkliste Anhang A1 (eher formal, als Weiterlese-Tipp).
  - Herstellerangaben: OpenAI „Enterprise privacy“ (Updated 08.01.2026), https://openai.com/enterprise-privacy/ – ChatGPT Business: standardmäßig kein Training mit Geschäftsdaten, DPA abschließbar; Anthropic „Is my data used for model training?“ (16.03.2026), https://privacy.claude.com/en/articles/10023580-is-my-data-used-for-model-training – Free/Pro/Max: Training nur bei erlaubter Einstellung „Model Improvement“; Team/Enterprise-Artikel noch nicht gelesen.
- Worum es geht: Die am häufigsten gegoogelte Datenschutzfrage zu KI (Head of KMI, CON-004), seit 25.10. im Themenspeicher, jetzt mit gelesenem Volltext der Behörden. Kern: Nicht „verboten oder erlaubt“, sondern drei Stellschrauben, die der Betrieb selbst in der Hand hat – was eingegeben wird (Personenbezug auch ohne Namen), in welches Konto (Firmenkonto, Training aus, Historie bewusst), und welche Regel das Team kennt.
- Warum für KMU: Trifft Inhaber, Büro und Sachbearbeitung in Betrieben mit 5–100 Beschäftigten, die Kundenmails, Angebote, Reklamationen oder Personaltexte in KI-Werkzeuge kopieren – laut IW (Board `iw-ki-gratis-tools-kleine-betriebe`) nutzt jeder zweite kleine KI-Betrieb nur Gratis-Tools. Handlung (Lehre 20.11.): heute im eigenen Werkzeug Training-Einstellung prüfen, private Konten für Geschäftliches abstellen, eine Teamregel mit zwei erlaubten und zwei verbotenen Beispielen aufschreiben (DSK Rn. 36). Einschränkung offen: keine Rechtsberatung; DSK-Papier von 2024 (Behördenauffassung, kein Gesetz); Anbieterangaben ändern sich – mit Stand-Datum.
- Unsere Idee: Den Datenschutz-Teil, der in mehreren Board-Ideen nur am Rand vorkommt (IW-Gratis-Tools, Zugänge, Arbeitszeugnis-Test), einmal sauber und kurz beantworten, damit alle darauf verlinken können.
- Was der Leser danach tun kann: die drei Fragen vor jedem Einfügen stellen, Einstellungen im eigenen Konto prüfen, Teamregel auf einer Seite festhalten.
- Abgrenzung/Dublettencheck: Index (51 Einträge, Stand 27.12.2026) – kein Datenschutz-Leitfaden zu Texteingaben. Board: `werkzeuge-besprechungsnotizen-datenschutz` (Aufnahmen/Transkription), `iw-ki-gratis-tools-kleine-betriebe` (Studie, Gratis vs. bezahlt), `ki-zugaenge-im-team-verteilen` (wer welchen Zugang) – gegenseitig verlinken, nicht doppeln. Speicher: `ki-gedaechtnis-kontext-training` (Grundlagen, was mit Eingaben technisch passiert) – Till entscheidet, ob einer oder zwei Beiträge. `ki-kompetenz-pflicht-mitarbeiter` (AI Act) – hier kein Pflicht-Überblick, sondern Prüfliste.
- Relevanz: 9/10 (Betroffenheit 2, Handlung 2, Quelle 2, Neuheit 2, Passung 1) – Passung 1: Rechtsnähe nach Tills NEIN vom 20.11.; deshalb strikt als Prüfliste mit Handlung, nicht als Rechtslage.
- Monatsrhythmus: zeitloser Wissens-Puffer (Soll 1–2, seit acht Läufen 0). Vorschlag: Di 29.12. oder Do 31.12., falls Till die Termine nicht streicht (Wochenbericht KW 52 Frage 14) – sonst Di 12.01. oder Di 19.01.2027. Braucht keinen Test von Till.
- Braucht von Till: Ja/Nein und Einschätzung in 2–3 Sätzen (Wie hält er es selbst mit Kundendaten in KI-Werkzeugen? Firmen- oder Privatkonto – nur wenn er es sagt) – sonst INTERN-Vorschlag.
- Von dir hilfreich: ob der Beitrag mit `ki-gedaechtnis-kontext-training` zusammengehen soll.
- Details: entwuerfe/kundendaten-in-ki-datenschutz/quellen.md
- Verlauf: 2026-10-25 Ideen-Agent: Idee im Themenspeicher (nur DSK-Pressemitteilung gelesen) · 2026-11-29 Ideen-Agent: Ergänzung OpenAI-Preisseite · 2026-12-27 Ideen-Agent (Lauf So 7:47): vorgeschlagen · DSK-Volltext, LfDI-MV-Leitfaden 07/2026, OpenAI- und Anthropic-Datenschutzseiten am Original gelesen

## Archiv

(noch leer)
