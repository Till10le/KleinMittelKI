# Kennzahlen

Baseline 20.11.2026. Nur tatsächlich gemessene Werte mit Quelle. Was nicht messbar war, steht als „nicht verfügbar“ mit Grund.
Fortschreibung wöchentlich (freitags): neue Spalte rechts anhängen, alte Werte nie überschreiben.
Messort: Box von Head of KMI, `curl` und Repo-Auswertung, jeweils eine Messung.

## Gemessen

| Kennzahl | Baseline 20.11.2026 | KW 48 (27.11.) | KW 49 (04.12.) | KW 50 (11.12.) | KW 51 (18.12.) | KW 52 (25.12.) | Quelle |
|---|---|---|---|---|---|---|---|
| Veröffentlichte Beiträge | 22 | 25 (neu: pwc-mittelstand-ki-controlling 23.11., ki-ablage-selbstversuch 23.11., #8 Die Ablage, die für mich mitdenkt 24.11.; alle von Till direkt in Ghost) | 25 (Sitemap = Index 03.12.; neu: iu-studie-ki-mehrarbeit 30.11., von Till direkt). Hinweis: KW-48-Wert 25 zählte #8 mit (nur Newsletter, Web 404); vergleichbar 24 → 25 | 27 (Sitemap = Index 11.12.; neu: chatgpt-empfiehlt-betriebe-… 07.12., von Till direkt; nano-banana-3-bildbearbeitung-kmu 10.12., Redaktion nach Tills Chat-Freigabe) | 28 (Sitemap = Index 16.12.; neu: ki-lokal-nutzen-open-weight-modelle 14.12., mit Till im Chat überarbeitet und über Ghost-Editor veröffentlicht) | 28 (Sitemap = Index 24.12.; kein neuer Web-Beitrag seit 14.12.) | `sitemap-posts.xml` (22 URLs) und `redaktion/blog-index.json` (Stand 19.11.) |
| Versendete Newsletter-Ausgaben | 7 (06.10. bis 17.11.) | | 9 (#8 24.11., #9 01.12.; beide von Till selbst versendet) | 10 (#10 08.12., von Till selbst versendet) | 11 (#11 15.12. 7:05, Redaktion nach Tills Chat-Freigabe) | 12 (#12 22.12. 7:05 „KI zwischen den Jahren – drei Fragen für 2027“, von Till selbst in Ghost versendet) | `redaktion/blog-index.json`, Status `sent` |
| Entwürfe in Ghost | 8 | | 10 | 12 | 11 | 11 | `redaktion/blog-index.json`, Status `draft` |
| Beiträge je Rubrik | Entwicklungen 7 · Studien & Zahlen 5 · Leitfäden 4 · KI in der Praxis 3 · Grundlagen 2 · Lageberichte 1 | | | | Entwicklungen 8 · Studien & Zahlen 7 · Leitfäden 5 · KI in der Praxis 4 · Grundlagen 3 · Lageberichte 1 | Entwicklungen 8 · Studien & Zahlen 7 · Leitfäden 5 · KI in der Praxis 4 · Grundlagen 3 · Lageberichte 1 | `redaktion/blog-index.json` |
| Letzte Veröffentlichung | 13.11.2026 (modellwahl-kanonen-auf-spatzen) | 24.11.2026 (8-die-ablage-die-fuer-mich-mitdenkt) | 30.11.2026 (iu-studie-ki-mehrarbeit) | 10.12.2026 (nano-banana-3-bildbearbeitung-kmu) | 14.12.2026 (ki-lokal-nutzen-open-weight-modelle) | 14.12.2026 (ki-lokal-nutzen-open-weight-modelle) | `sitemap.xml` lastmod Posts, Index |
| Seiten in der Sitemap | 13 Seiten, 22 Beiträge, 6 Tags, 1 Autor | | 25 Beiträge (sitemap-posts.xml) | 27 Beiträge (sitemap-posts.xml) | 28 Beiträge (sitemap-posts.xml) | 28 Beiträge (sitemap-posts.xml) | `sitemap-*.xml` |
| Seitentitel über 60 Zeichen | 9 von 22 Beiträgen | 0 von 25 (nach SEO-002) | | | | | `<title>` der Beitragsseiten |
| Meta-Beschreibung vorhanden | 22 von 22 Beiträgen (116–168 Zeichen) | | | | | | `<meta name="description">` |
| Beiträge ohne Link auf andere Beiträge im Text | 6 von 22 | | | | | | Artikel-HTML, Mustererkennung |
| Canonical, Open Graph, Twitter Card, Article-Schema | auf allen 22 Beiträgen und der Startseite vorhanden | | | | | | Seitenquelltext |
| Antwortzeit Startseite / Beiträge | 0,3 s / 0,2–0,7 s (gesamt, 1 Messung) | 0,8 s Startseite (1 Messung) | 0,28 s Startseite (1 Messung) | 0,39 s Startseite (1 Messung) | 0,38 s Startseite (1 Messung) | 0,43 s Startseite (1 Messung) | `curl -w %{time_total}`; Startseite 52 KB |
| Newsletter-Anmeldeformular | auf Startseite und jedem Beitrag; kein Portal-Skript, keine eigene Seite (`/newsletter/` = 404) | /newsletter/ weiterhin 404 | /newsletter/ weiterhin 404 | /newsletter/ weiterhin 404 | /newsletter/ weiterhin 404 | /newsletter/ weiterhin 404 | Seitenquelltext, `curl` |
| `robots.txt`, RSS, `llms.txt` | vorhanden; RSS liefert 15 Einträge | RSS liefert 15 Einträge | RSS liefert 15 Einträge | RSS liefert 15 Einträge | RSS liefert 15 Einträge | RSS liefert 15 Einträge | `curl` |

## Google Search Console (sc-domain:kleinmittelki.de)

Abgefragt am 27.11.2026 von Head of KMI über den Search-Console-Connector (`dataState: all`, 26.11. noch unvollständig). Datumsangaben in Pacific Time.

| Kennzahl | KW 48 (20.–26.11.2026) | Quelle |
|---|---|---|
| Klicks | 4 | Search Analytics, gesamt |
| Impressionen | 167 | Search Analytics, gesamt |
| Klickrate | 2,4 % | Search Analytics, gesamt |
| Ø Position | 23,0 | Search Analytics, gesamt |
| Stärkste Seite | ki-plakate-muessen-nicht-nach-ki-aussehen: 59 Impressionen, 2 Klicks, Ø Pos. 6,1 | Dimension page |
| Sitemap | eingereicht 45 URLs (+25 Bilder), „indexed“ 0 laut Sitemap-Bericht, zuletzt geladen 25.11. | listSitemaps |

| Kennzahl | KW 49 (27.11.–03.12.2026) | Quelle |
|---|---|---|
| Klicks | 6 | Search Analytics, gesamt |
| Impressionen | 162 | Search Analytics, gesamt |
| Klickrate | 3,7 % | Search Analytics, gesamt |
| Ø Position | 15,6 | Search Analytics, gesamt |
| Stärkste Seiten | ueber-mich: 11 Impr., 4 Klicks, Pos. 5,3 · ki-plakate-muessen-nicht-nach-ki-aussehen: 61 Impr., 2 Klicks, Pos. 5,8 | Dimension page |
| Suchanfragen | nur Einzelimpressionen (je 1–2), z. B. „ki für unternehmenswissen“ Pos. 5,5, „ki agenten“ Pos. 21 | Dimension query |
| Sitemap | 45 URLs (+25 Bilder) eingereicht, „indexed“ 0, zuletzt geladen 04.12. | listSitemaps |

Abgefragt am 04.12.2026 von Head of KMI über den Search-Console-Connector (`dataState: all`, 03.12. ggf. unvollständig).

| Kennzahl | KW 50 (04.12.–10.12.2026) | Quelle |
|---|---|---|
| Klicks | 4 | Search Analytics, gesamt |
| Impressionen | 209 | Search Analytics, gesamt |
| Klickrate | 1,9 % | Search Analytics, gesamt |
| Ø Position | 23,8 | Search Analytics, gesamt |
| Stärkste Seiten | ki-plakate-muessen-nicht-nach-ki-aussehen: 61 Impr., 1 Klick, Pos. 5,5 · chatgpt-claude-gemini-ki-modelle-erklaert: 18 Impr., 1 Klick, Pos. 54,1 · Startseite: 4 Impr., 1 Klick · chatgpt-empfiehlt-betriebe-…: 6 Impr., Pos. 74 | Dimension page |
| Suchanfragen | weiter nur 1–7 Impressionen je Anfrage, keine mit sichtbarem Klick; z. B. „ki agenten kmu“ 7 Impr. Pos. 82,9, „ki einführen ohne chaos“ 2 Impr. Pos. 6 | Dimension query |
| Sitemap | 46 URLs (+26 Bilder) eingereicht, „indexed“ 0, zuletzt geladen 10.12. | listSitemaps |

Abgefragt am 11.12.2026 von Head of KMI über den Search-Console-Connector (`dataState: all`, 10.12. ggf. unvollständig).

| Kennzahl | KW 51 (11.12.–17.12.2026) | Quelle |
|---|---|---|
| Klicks | 2 | Search Analytics, gesamt |
| Impressionen | 224 | Search Analytics, gesamt |
| Klickrate | 0,9 % | Search Analytics, gesamt |
| Ø Position | 17,5 | Search Analytics, gesamt |
| Stärkste Seiten | ki-plakate-muessen-nicht-nach-ki-aussehen: 64 Impr., 2 Klicks, Pos. 6,1 · ki-nutzung-unternehmen-bitkom-2026: 45 Impr., 0 Klicks, Pos. 6,6 · ki-agenten-was-nach-dem-chatbot-kommt-…: 19 Impr., Pos. 69,5 · chatgpt-claude-gemini-ki-modelle-erklaert: 18 Impr., Pos. 17,0 · pwc-mittelstand-ki-controlling: 17 Impr., Pos. 21,5 | Dimension page |
| Suchanfragen | weiter nur 1–7 Impressionen je Anfrage, keine mit sichtbarem Klick; z. B. „ki assistent für unternehmenswissen“ 7 Impr. Pos. 11,0, „ki agenten kmu“ 6 Impr. Pos. 85,3, „claude unternehmen“ 5 Impr. Pos. 11,0, „ki plattform für unternehmenswissen“ 4 Impr. Pos. 5,5 | Dimension query |
| Sitemap | 48 URLs (+28 Bilder) eingereicht, „indexed“ 0, zuletzt geladen 17.12. | listSitemaps |

Abgefragt am 18.12.2026 von Head of KMI über den Search-Console-Connector (`dataState: all`, 17.12. noch unvollständig).

| Kennzahl | KW 52 (18.12.–24.12.2026) | Quelle |
|---|---|---|
| Klicks | 11 | Search Analytics, gesamt |
| Impressionen | 429 | Search Analytics, gesamt |
| Klickrate | 2,6 % | Search Analytics, gesamt |
| Ø Position | 9,0 | Search Analytics, gesamt |
| Stärkste Seiten | ki-plakate-muessen-nicht-nach-ki-aussehen: 202 Impr., 9 Klicks, Pos. 5,4 · chatgpt-claude-gemini-ki-modelle-erklaert: 84 Impr., 0 Klicks, Pos. 8,1 · pwc-mittelstand-ki-controlling: 29 Impr., 0 Klicks, Pos. 6,6 · ki-nutzung-unternehmen-bitkom-2026: 27 Impr., 1 Klick, Pos. 7,0 · ki-agenten-was-nach-dem-chatbot-kommt-…: 20 Impr., 0 Klicks, Pos. 45,0 · Startseite: 15 Impr., 1 Klick, Pos. 18,4 | Dimension page |
| Suchanfragen | erste Anfrage im zweistelligen Bereich: „typische ki plakate“ 25 Impr. Pos. 6,5 (0 Klicks); daneben u. a. „ki agenten kmu“ 6 Impr. Pos. 69,5, „claude für unternehmen“ 5 Impr. Pos. 8,6, „claude ki modelle“ 5 Impr. Pos. 25,6, „typisches ki plakat“ 5 Impr. Pos. 10,4, „wie funktioniert die ki-analyse technischer zeichnungen?“ 4 Impr. Pos. 4,3 | Dimension query |
| Sitemap | 48 URLs (+28 Bilder) eingereicht, „indexed“ 0, zuletzt geladen 25.12. | listSitemaps |

Abgefragt am 25.12.2026 von Head of KMI über den Search-Console-Connector (`dataState: all`, 24.12. noch unvollständig).

Hinweis: Die Sitemap-Angabe „indexed 0“ ist bei neuen Properties oft verzögert; Klicks und Impressionen belegen, dass Seiten im Index sind. Vorwoche (13.–19.11.) nicht vergleichbar, Property erst seit 20.11.

## Aus Ghost (Admin API, nur lesen)

Gemessen am 20.11.2026, 17:12 UTC mit `python3 tools/ghost.py kennzahlen` (nur GET, Claude-Sitzung in „KMK-Ghost“, Aufgabe AUD-001).
Fortschreibung: Befehl erneut ausführen, neue Spalte rechts anhängen.

| Kennzahl | 20.11.2026 | Quelle |
|---|---|---|
| Mitglieder gesamt | 22 | `members/` (Seitenangabe `total`) |
| davon frei / bezahlt / geschenkt | 22 / 0 / 0 | `members/?filter=status:…` |
| Newsletter-Abos „KLEIN. MITTEL. KI.“ (aktiv) | 22 (22) | `newsletters/?include=count.members,count.active_members` |
| Beiträge veröffentlicht · nur Newsletter (`sent`) · eingeplant · Entwürfe · gesamt | 22 · 7 · 0 · 10 · 39 | `posts/?filter=status:…` |

Hinweis: Unter den 22 Mitgliedern ist Tills eigene Kontrolladresse (Mitglieder-Notiz „Redaktions-Kontrolle Newsletter“, seit 27.10.).

Fortschreibung KW 48: **nicht gemessen** – der Ghost-Admin-Schlüssel liegt nur in der Claude-Umgebung „KMK-Ghost“; seit dem Wochenbericht KW 47 (22.11.: 22 Mitglieder, 22 Abos) kein neuer `ghost.py kennzahlen`-Lauf im Repo.

Fortschreibung KW 49: Mitglieder 23 (alle frei, inkl. Kontrolladresse), Newsletter-Abos 23 – gemessen 29.11. von Claude (`ghost.py kennzahlen`, Beleg `redaktion/berichte/woche-2026-48.md`). Kein eigener Lauf von Head of KMI (Schlüssel nur in „KMK-Ghost“); Empfänger, Öffnungen und Klicks von #8 und #9 nicht gemessen.

Fortschreibung KW 50: **nicht gemessen** – kein neuer `ghost.py kennzahlen`-Lauf seit 29.11. (Schlüssel nur in „KMK-Ghost“); Mitgliederzahl sowie Empfänger, Öffnungen und Klicks von #10 offen.

Fortschreibung KW 51 (Stand 13.12.2026): Mitglieder 23 (alle frei, inkl. Kontrolladresse; unverändert seit 29.11.), Newsletter-Abos 23 – gemessen 13.12. 06:51 UTC von Claude (`ghost.py kennzahlen`, Beleg `redaktion/berichte/woche-2026-50.md`). Kein eigener Lauf von Head of KMI (Schlüssel nur in „KMK-Ghost“); Empfänger, Öffnungen und Klicks von #11 (versendet 15.12.) erst nach dem nächsten Sonntags-Lauf (20.12.) messbar.

Fortschreibung KW 52 (Stand 20.12.2026): Mitglieder 23 (alle frei, inkl. Kontrolladresse; unverändert seit 29.11.), Newsletter-Abos 23 – gemessen 20.12. 06:51 UTC von Claude (`ghost.py kennzahlen`, Beleg `redaktion/berichte/woche-2026-51.md`). Kein eigener Lauf von Head of KMI (Schlüssel nur in „KMK-Ghost“); Empfänger, Öffnungen und Klicks von #12 (versendet 22.12.) erst nach dem nächsten Sonntags-Lauf (27.12.) messbar.

### Newsletter je Versand

Öffnungsrate = geöffnet / zugestellt. Klickrate = Mitglieder mit mindestens einem Klick (Ghost `count.clicks`) / zugestellt.
Öffnungen sind ein Näherungswert (Apple Mail Privacy Protection meldet Öffnungen automatisch).

| Versand | Ausgabe | Empfänger | zugestellt | geöffnet | Öffnungsrate | Klicker | Klickrate |
|---|---|---|---|---|---|---|---|
| 15.12.2026 | #11: KI, die das Haus nicht verlässt | 23 | – (Basis 23, Stand 20.12., 5 Tage nach Versand) | 15 | 65,2 % | 3 | 13,0 % |
| 08.12.2026 | #10: Was ChatGPT über deinen Betrieb sagt | 23 | – (Basis 23, Stand 13.12., 5 Tage nach Versand) | 10 | 43,5 % | 2 | 8,7 % |
| 01.12.2026 | #9: Was dein Team mit KI schon macht | 23 | – (Basis 23, Stand 13.12.) | 14 | 60,9 % | 4 | 17,4 % |
| 17.11.2026 | #7: Welches KI-Modell für welche Aufgabe? | 22 | 22 | 12 | 54,5 % | 4 | 18,2 % |
| 10.11.2026 | #6: Folien ohne KI-Look und KI ohne Anwendungsfall | 22 | 22 | 12 | 54,5 % | 3 | 13,6 % |
| 03.11.2026 | #5: Was Betriebe bei KI bremst und wie viel Technik reicht | 22 | 22 | 12 | 54,5 % | 2 | 9,1 % |
| 27.10.2026 | #4: KI-Ergebnisse prüfen und wer für den Chatbot haftet | 22 | 22 | 13 | 59,1 % | 4 | 18,2 % |
| 20.10.2026 | #3: Was KI-Agenten können und warum gepflegtes Wissen zählt | 18 | 18 | 12 | 66,7 % | 4 | 22,2 % |
| 13.10.2026 | #2: Protokoll per KI – was gut lief und wo die Fehler steckten | 15 | 14 (1 fehlgeschlagen) | 9 | 64,3 % | 2 | 14,3 % |
| 06.10.2026 | #1: KI-Plakate müssen nicht nach KI aussehen | 8 | 8 | 6 | 75,0 % | 3 | 37,5 % |

Beobachtung (keine Bewertung): Die Empfängerzahl steht seit dem 27.10. bei 22; geöffnet haben seitdem je 12–13.
Nicht lesbar mit dem Integrations-Schlüssel: `emails/` (Ghost: „API tokens do not have permission to access this endpoint“), Seitenaufrufe/Besucher.

## Nicht verfügbar

| Kennzahl | Grund |
|---|---|
| Mitglieder / Newsletter-Abonnenten (gesamt, frei, bezahlt) | **Überholt 20.11.2026:** jetzt gemessen, siehe „Aus Ghost“. Ursprünglich: Kein Ghost-Admin- oder Content-Schlüssel auf der Box; er liegt nur in der Claude-Umgebung „KMK-Ghost“. `tools/ghost.py` hat keinen Lesebefehl dafür (Aufgabe AUD-001) |
| Öffnungs- und Klickrate der Newsletter | **Überholt 20.11.2026:** jetzt gemessen, siehe „Aus Ghost“. Ursprünglich: wie oben |
| Seitenaufrufe, Besucher, Herkunft | Ghost Analytics nur mit Admin-Zugang einsehbar; kein Zugang |
| Google-Klicks, Impressionen, Position, Indexabdeckung | Search Console kennt `kleinmittelki.de` nicht (das Konto sieht nur `sc-domain:tributoo.com`); Aufgabe SEO-001 |
| Anzahl indexierter Seiten | `site:`-Suche lieferte keine Ergebnisse (kein Beleg für oder gegen Indexierung); Search Console fehlt |
| Backlinks, LinkedIn-Follower und -Reichweite | kein Zugang, keine Auswertung eingerichtet |
