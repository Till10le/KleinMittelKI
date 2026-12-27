# Quellen: ki-agent-versteckte-befehle

Gesammelt vom Ideen-Agenten, Lauf So 27.12.2026 7:47. Alle Originale selbst gelesen am 27.12.2026. Passagen in eigenen Worten, kurze Zitate wörtlich.

## 1. BSI, „Basisschutz gegen Indirect Prompt Injections in dokumentbasierten LLM-Chats“, Version 1.0 vom 14.09.2026
- URL: https://www.bsi.bund.de/SharedDocs/Downloads/DE/BSI/KI/Basisschutz_Indirect-Prompt-Injections_LLM.pdf?__blob=publicationFile&v=6
  (verlinkt auf https://www.bsi.bund.de/DE/Themen/Unternehmen-und-Organisationen/Informationen-und-Empfehlungen/Kuenstliche-Intelligenz/kuenstliche-intelligenz_node.html)
- Angreifer verstecken Anweisungen im Inhalt eines Dokuments – nicht nur im sichtbaren Text, auch in Metadaten, Annotationen, Kommentaren; z. B. unsichtbare Unicode-Zeichen oder weiße Schrift auf weißem Grund. Folgen erfolgreicher Angriffe: Datenabfluss, Offenlegung des System-Prompts, falsch erledigte Aufgaben.
- Das Dokument steht stellvertretend für jede externe Datenquelle (auch Webseiten).
- BSI wies schon 2023 darauf hin, dass keine zuverlässige Gegenmaßnahme existiert, die das Problem vollständig beseitigt; auch gezielte Abwehr lässt sich durch adaptive Angriffe umgehen.
- Kern: „Ein LLM kann alleine nicht zwischen User-Prompt, Systemanweisungen, externen Anweisungen und Daten unterscheiden.“
- Zielgruppe: Betreiber/Entwickler dokumentbasierter LLM-Chats (fünf Basismaßnahmen: Eingabe-Bereinigung, Vertrauensbereich-Trennung, gehärteter System-Prompt, Modellauswahl, Egress-Filter). **Nicht** an Endnutzer gerichtet – im Beitrag so sagen; für Betriebe nur die Botschaft „nicht vollständig lösbar“ übernehmen.
- Ältere Warnung: BSI, „Indirect Prompt Injections – Intrinsic Vulnerability in Application-Integrated AI Language Models“, 23.07.2023, https://www.bsi.bund.de/SharedDocs/Cybersicherheitswarnungen/EN/2023/2023-249034-1032.pdf – nur Landingpage gelesen (Titel, Datum), Volltext nicht.

## 2. OWASP Gen AI Security Project, „LLM01:2025 Prompt Injection“
- URL: https://genai.owasp.org/llmrisk/llm01-prompt-injection/
- Direkte Injection: Eingabe des Nutzers selbst verändert das Verhalten. Indirekte: „when an LLM accepts input from external sources, such as websites or files“.
- Beispiele u. a.: E-Mail-Assistent (Szenario 5), manipuliertes Dokument in Wissensbasis (4), Lebenslauf mit versteckten Anweisungen kippt die Bewertung (6), Webseite mit versteckten Anweisungen lässt Gesprächsinhalte abfließen (2).
- Gegenmaßnahmen u. a.: geringste nötige Rechte („least privilege“), Mensch bestätigt privilegierte Aktionen („human-in-the-loop controls for privileged operations“).
- „it is unclear if there are fool-proof methods of prevention for prompt injection“.

## 3. Google GenAI Security Team, „Mitigating prompt injection attacks with a layered defense strategy“, 13.06.2025
- URL: https://blog.google/security/mitigating-prompt-injection-attacks/ (alte Adresse security.googleblog.com leitet um)
- Indirekte Injection: versteckte Anweisungen in E-Mails, Dokumenten, Kalendereinladungen.
- Schutzschichten für Gemini in Workspace: Klassifikatoren, zusätzliche Sicherheitsanweisungen, Bereinigung von Markdown/verdächtigen Links, Nutzerbestätigung bei riskanten Aktionen (Beispiel: Kalendertermine löschen), Hinweise an Nutzer.
- Google sagt nicht, dass der Schutz vollständig ist: Ziel sei, Aufwand und Kosten für Angreifer deutlich zu erhöhen. Herstellerangabe, Stand Juni 2025 (Gemini 2.5) – für den Agenten von Dez. 2026 nicht eigens bestätigt.

## 4. Google Workspace Updates, „Bringing the Gemini agent and new admin controls to Google Workspace Business plans“, 16.12.2026
- URL: https://workspaceupdates.googleblog.com/2026/12/bringing-gemini-agent-and-new-admin-controls-to-Google-Workspace-Business-plans.html
- Business Starter/Standard/Plus; in Standard/Plus Integration in Gmail, Docs, Drive, Kalender, Chat; entwirft Antworten, plant Termine, organisiert Dateien, mehrstufige und geplante Aufgaben, vom Admin freigegebene Konnektoren.
- Bestandskunden: einmaliges Opt-in ab 16.12.2026, Rollout bis Januar 2027; danach domainweit, Anpassung nach Organisationseinheit/Gruppe möglich. Drittanbieter-Modelle und Prepaid-Guthaben standardmäßig aus.
- Prompt Injection und Nutzerbestätigung vor Aktionen erwähnt der Beitrag **nicht**. Ob der Agent Mails selbst versendet, steht nicht im Text.

## 5. LfDI Mecklenburg-Vorpommern, „Datenschutzkonformer und digital-souveräner Einsatz von Künstlicher Intelligenz mit beschränktem oder minimalem Risiko“, Version 1.0, Juli 2026 (an KMU und kleinere Verwaltungen gerichtet)
- URL: https://www.datenschutz-mv.de/static/DS/Dateien/Publikationen/Broschueren/KI_Leitfaden_LfDI%20MV_07_2026.pdf
- Anhang A2 „KI-Agenten“: drei kritische Eigenschaften („tödliche Dreifaltigkeit“, nach einem Palo-Alto-Blog): Zugriff auf private/interne Daten, Zugriff auf nicht vertrauenswürdige Inhalte im Internet, autonome Fähigkeit zur externen Kommunikation.
- „Ungemanagte KI-Agenten sind per se nicht sicher und stellen ein nicht kalkulierbares Risiko dar.“
- Prompt Injection = „Manipulation durch versteckte Befehle“; sechs „Agenten-Fallen“ nach Franklin et al. (SSRN, März 2026, nicht selbst gelesen) – u. a. verborgene Befehle in HTML/Multimedia, verfälschte Fakten in der Wissensbasis, Manipulation des Menschen, der am Ende entscheidet.
- Aufgabe der Nutzenden: Agenten kritisch managen, kontinuierlich prüfen, letztinstanzlich entscheiden (vor allem bei Haftung).

## Eigener Blog (Abgrenzung)
- „KI-Agenten: Was nach dem Chatbot kommt …“ (18.10.2026), https://www.kleinmittelki.de/ki-agenten-was-nach-dem-chatbot-kommt-und-was-kmu-davon-haben/ – öffentlich gelesen 27.12.: Abschnitt „Warum Zugriff das eigentliche Risiko ist“, erwähnt Prompt Injection / versteckte Anweisungen **nicht**.

## Nicht gefunden / offen
- Keine belastbare Zahl, wie oft Prompt-Injection-Angriffe gegen kleine Betriebe vorkommen – nicht erfinden.
- Microsoft- und OpenAI-Doku zu Schutz bei Agenten mit Postfachzugriff nicht gelesen.
