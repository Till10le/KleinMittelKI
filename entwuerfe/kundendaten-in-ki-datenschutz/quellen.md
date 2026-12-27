# Quellen: kundendaten-in-ki-datenschutz

Gesammelt vom Ideen-Agenten, Lauf So 27.12.2026 7:47. Alle Originale selbst gelesen am 27.12.2026. Passagen in eigenen Worten, kurze Zitate wörtlich.

## 1. DSK, Orientierungshilfe „Künstliche Intelligenz und Datenschutz“, Version 1.0 vom 06.05.2024 (Volltext)
- URL: https://www.datenschutzkonferenz-online.de/media/oh/20240506_DSK_Orientierungshilfe_KI_und_Datenschutz.pdf
- Zielgruppe: in erster Linie Verantwortliche, die KI-Anwendungen einsetzen; Schwerpunkt LLM-Chatbots. Kein abschließender Anforderungskatalog.
- Rn. 4: Einsatzfelder ganz ohne personenbezogene Daten unterliegen nicht dem Datenschutzrecht – aber Personenbezug kann sich aus vielen Merkmalen ergeben, nicht nur aus Name und Adresse.
- Rn. 15–20: geschlossene vs. offene Systeme; bei offenen (Cloud, unbestimmter Nutzerkreis) verlassen Eingaben den geschützten Bereich, Risiko der Weiterverarbeitung, Drittstaaten-Übermittlung; Rn. 18: auch nicht öffentliche dienstliche Informationen. Rn. 20: technisch geschlossene Systeme vorzugswürdig.
- Rn. 24: prüfen, ob Ein-/Ausgaben fürs Training genutzt werden und ob man das ausschließen kann; vorzugswürdig Anwendungen ohne Training mit Eingaben.
- Rn. 25: Eingabe-Historie – bei gemeinsamer Nutzung transparent machen, Nutzer sollen selbst entscheiden können.
- Rn. 36: ohne klare Regeln nutzen Beschäftigte KI eigenmächtig; klare, dokumentierte Weisungen, mit Beispielen erlaubter und verbotener Einsätze.
- Rn. 41–42: Arbeitgeber sollen Geräte und Accounts stellen; keine privaten Accounts; Accounts möglichst ohne Namen einzelner Beschäftigter, Funktions-E-Mail-Adresse.
- Rn. 43: Voreinstellungen bei Inbetriebnahme so wählen, dass kein Training mit Eingaben und keine Historie über die Sitzung hinaus.
- Rn. 48: Bei personenbezogenen Eingaben Transparenz und Rechtsgrundlage nötig.
- Rn. 49–51: Namen und Anschriften entfernen reicht regelmäßig nicht; Beispiel „Entwirf ein Arbeitszeugnis … für einen Kundenberater im Autohaus X“ kann Personenbezug haben.
- Rn. 62: besondere Kategorien (Gesundheit, Religion, Gewerkschaft …) grundsätzlich verboten, nur mit Ausnahme nach Art. 9 Abs. 2 DS-GVO.
- Abschnitt 3.3: Ergebnisse auf Richtigkeit prüfen.
- Suche nach neuerer DSK-Fassung zu LLM (27.12.): nichts gefunden; es gibt eine DSK-OH zu RAG-Systemen (Oktober 2025) – nicht gelesen.

## 2. LfDI Mecklenburg-Vorpommern, Leitfaden „Datenschutzkonformer und digital-souveräner Einsatz von KI mit beschränktem oder minimalem Risiko“, Version 1.0, Juli 2026
- URL: https://www.datenschutz-mv.de/static/DS/Dateien/Publikationen/Broschueren/KI_Leitfaden_LfDI%20MV_07_2026.pdf
- Richtet sich ausdrücklich an KMU und kleinere Verwaltungen. Anhang A1: Checkliste (Bestandsaufnahme, Rechtsgrundlage, Vorabprüfung/DSFA, TOM, Datenschutzerklärung, Art. 50 KI-VO). Eher formal – als Weiterlese-Tipp, nicht als Kern.

## 3. Anbieterangaben (Herstellerangaben, so benennen)
- OpenAI, „Enterprise privacy“, https://openai.com/enterprise-privacy/ („Updated“ 08.01.2026): für ChatGPT Business, Enterprise, API: „By default, we do not use your business data for training our models.“ DPA abschließbar; Admins steuern Aufbewahrung; gelöschte Chats binnen 30 Tagen entfernt (Ausnahmen gesetzlich).
- Anthropic, „Is my data used for model training?“, https://privacy.claude.com/en/articles/10023580-is-my-data-used-for-model-training (Stand 16.03.2026): gilt nur für Free/Pro/Max; Training, wenn der Nutzer die Einstellung „Model Improvement“ erlaubt (oder bei Sicherheitsmarkierung, ausdrücklicher Zustimmung); Incognito-Chats nie. Für Team/Enterprise verweist die Seite auf einen eigenen Artikel – **nicht gelesen**.
- Google Workspace: laut Workspace-Updates-Beitrag vom 16.12.2026 werden Workspace-Inhalte ohne Erlaubnis weder von Menschen geprüft noch zum Training genutzt (Herstellerangabe).

## Offen
- Claude-Artikel für kommerzielle Tarife, Microsoft-Copilot-Datenschutz (microsoft.com war im November gesperrt) noch lesen.
