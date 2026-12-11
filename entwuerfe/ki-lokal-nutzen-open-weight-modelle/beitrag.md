---
titel: "Eigene KI statt ChatGPT: Wann sich offene KI-Modelle für deinen Betrieb lohnen"
slug: ki-lokal-nutzen-open-weight-modelle
kategorie: Grundlagen
tags: [#wissen]
teaser: Offene KI-Modelle laufen auf eigener Hardware oder in deutschen Rechenzentren. Was eine lokale KI wirklich kann und welcher Weg zu deinem Betrieb passt.
fuer_kmu: Prüf zuerst deinen Arbeitsspeicher: Mit 16 GB kannst du ein kleines offenes Modell offline mit erfundenen Daten testen.
meta_title: "KI lokal nutzen: Was Open-Weight-Modelle für KMU leisten"
meta_description: KI lokal nutzen, ohne Daten in die Cloud zu schicken: Was Open-Weight-Modelle können, was dein Rechner braucht und welche deutschen Wege es gibt.
vorschaubild: vorschaubild.png
titelbild: titel-ki-lokal-nutzen-open-weight-modelle.jpg
---

INTERN – vor Veröffentlichung entfernen: Wissensbeitrag aus Tills eigenem Wissensartikel, mit Till im Chat erarbeitet und am 07.12. sowie 11.12.2026 gegen die Quellen geprüft (Claude). Vorschlag der Redaktion ist der zweite Absatz unter „Was das für den Mittelstand bedeutet“ (Ich-Form). Die Erklärbilder zeigen fiktive Motive, keinen Test, und sind so gekennzeichnet. Am 10.12.2026 auf Tills Wunsch alle Kasten- und Tabellen-Grafiken durch bildhafte Erklärbilder ersetzt („Neu und bildhaft“). Am 11.12.2026 auf Tills Wunsch final geschärft: Maschinen-Vergleich für Open Weights, Abschnitt „Welcher Weg passt zu deinem Betrieb?“, Beispiel-Anfrage zum Reinkopieren, Hoster erklärt; Preise IONOS/STACKIT neu geprüft.

Stell dir vor, eine Kundin schickt dir eine vertrauliche Anfrage: Grundriss, Budget, Wunschtermin. Du willst sie schnell zusammenfassen lassen. Der übliche Weg führt in einen Online-Dienst wie ChatGPT. Es gibt aber einen zweiten: Die KI läuft auf deinem eigenen Rechner, und die Anfrage verlässt das Haus nicht.

Möglich machen das sogenannte Open-Weight-Modelle, KI-Modelle zum Herunterladen. Am 1. Dezember 2026 hat auch Amazon eines vorgestellt. Was solche Modelle auf einem normalen Bürorechner leisten, welche Wege es gibt und wann sich eine eigene KI für deinen Betrieb lohnt, steht in diesem Beitrag.

```html
<div class="kmk-kurz" style="border:2px solid #111;border-left:10px solid #D7FF00;padding:18px 22px;margin:28px 0;background:#fff;color:#111"><p style="margin:0 0 12px;font-weight:700;font-size:13px;letter-spacing:3px;text-transform:uppercase;line-height:1.3">Das Wichtigste in 30 Sekunden</p><ul style="margin:0;padding-left:20px;display:grid;gap:8px;line-height:1.5"><li style="margin:0">Open-Weight-Modelle kannst du herunterladen und auf eigener Hardware betreiben. Deine Eingaben müssen dann nicht an einen KI-Dienst gehen.</li><li style="margin:0">Was auf einen Bürorechner passt, ist eine solide Alltagshilfe, aber kein Spitzenmodell. Die stärksten offenen Modelle sind riesig und laufen nur im Rechenzentrum.</li><li style="margin:0">Der Mittelweg: Anbieter wie IONOS und STACKIT betreiben offene Modelle in deutschen Rechenzentren. Eigene Hardware brauchst du dafür nicht.</li><li style="margin:0">Woher ein Modell kommt, sagt nichts darüber, wo es rechnet. Die Datenschutz-Kritik an DeepSeek betrifft die App, nicht das heruntergeladene Modell.</li><li style="margin:0">Ausprobieren kostet nichts außer etwas Zeit: Programm installieren, kleines Modell laden, WLAN aus.</li></ul></div>
```

## Was Open Weights sind

Ein KI-Modell lernt im Training aus riesigen Textmengen. Dabei stellt es Milliarden Zahlenwerte ein, die sogenannten Gewichte, auf Englisch weights. Man kann sie sich wie die Stellschrauben einer sehr komplexen Maschine vorstellen: Keine einzelne Schraube speichert eine Antwort, erst das Zusammenspiel erzeugt sie. Wie viele Stellschrauben ein Modell hat, steht oft im Namen. 20B bedeutet rund 20 Milliarden, man spricht von Parametern.

Bei ChatGPT und Co. ist das wie bei einer Maschine, die in der Halle des Herstellers steht: Du schickst deinen Auftrag hin und bekommst das Ergebnis zurück. Die Gewichte verlassen den Hersteller nie. Bei einem Open-Weight-Modell stellt der Hersteller dir die fertig eingestellte Maschine zum Mitnehmen hin. Du kannst sie in deine eigene Werkstatt stellen, also auf deinen Rechner. Dann sind Strom, Platz und Wartung aber auch deine Sache. Bedienen lässt sich das Modell mit einem Programm wie LM Studio, das aussieht wie ein gewohnter Chat und seit Juli 2025 auch im Betrieb kostenlos ist. Wie Anwendung und Modell zusammenhängen, erklärt der Beitrag [ChatGPT ist nicht das KI-Modell](https://www.kleinmittelki.de/chatgpt-claude-gemini-ki-modelle-erklaert/).

Übrigens: Open Weight ist nicht dasselbe wie Open Source. Für echte Open-Source-KI verlangt die Open Source Initiative zusätzlich den nötigen Code und ausreichende Angaben zu den Trainingsdaten. Für deinen Betrieb zählt vor allem die Lizenz, dazu weiter unten mehr.

## Was eine KI auf dem eigenen Rechner kann und was nicht

Hier liegt das größte Missverständnis. Die besten offenen Modelle sind tatsächlich stark: Im AI Index 2026 der Universität Stanford liegt das beste offene Modell in der Arena, einer Rangliste auf Basis von Nutzerbewertungen, nur knapp hinter dem besten geschlossenen: 1.454 zu 1.503 Punkte. Doch diese Spitzenmodelle sind riesig. Amazons neues Modell Ergo hat 1,1 Billionen Parameter, Kimi K3.1 Pro von Moonshot AI sogar 2,8 Billionen. Sie laufen nur im Rechenzentrum.

Auf einen guten Büro-Laptop passen Modelle bis etwa 20 Milliarden Parameter, mit mehr Speicher auch etwas größere. Die sind deutlich schwächer. OpenAI vergleicht sein offenes Modell gpt-oss-20b, das mit 16 GB Speicher auskommt, selbst mit o3-mini, einem eigenen Cloud-Modell von Anfang 2025. Für viele Alltagsaufgaben reicht das gut, für knifflige Analysen weniger. Dass nicht jede Aufgabe das stärkste Modell braucht, zeigt auch der Beitrag [Mit Kanonen auf Spatzen](https://www.kleinmittelki.de/modellwahl-kanonen-auf-spatzen/).

![Erklärbild: Zwei Laptops mit lokaler KI ohne Internet. Links fasst die KI eine Kundenanfrage zu einer neuen Küche in drei Punkten zusammen, gut lösbar. Rechts soll sie zwei Lieferverträge vergleichen und liefert eine Antwort, die sicher klingt, aber Lücken haben kann.](kmk-open-weights-e1.png "Fiktives Motiv, kein Test. Wie gut es für deine Aufgaben reicht, zeigt am besten ein eigener Versuch.")

Dazu kommt: Ein lokales Modell kennt weder deine Unterlagen noch aktuelle Ereignisse. Deine Dokumente kann es trotzdem nutzen. Eine Zusatzsoftware sucht dann die passenden Abschnitte heraus und gibt sie dem Modell mit, Fachleute nennen das RAG. LM Studio bringt eine einfache Dokumentensuche schon mit, auch ohne Internet.

## Drei Wege, ein offenes Modell zu nutzen

Ein offenes Modell muss nicht auf deinem Rechner laufen. Es gibt drei Wege, und sie unterscheiden sich vor allem darin, wohin deine Daten gehen.

![Erklärbild: Drei Wege für eine Kundenanfrage. Beim Online-Dienst wandert sie ins Rechenzentrum des Anbieters, beim deutschen Hoster in ein Rechenzentrum in Deutschland, beim eigenen Rechner bleibt sie im Betrieb.](kmk-open-weights-e2.png "Woher ein Modell kommt, ist das eine. Wo es rechnet, entscheidest du. Die genannten Anbieter sind Beispiele, keine Empfehlung.")

Ein lokales Modell ist dabei nicht automatisch dicht. Websuche, externe Schnittstellen, Nutzungsstatistiken oder Fernwartung können Daten nach außen schicken. Entscheidend ist das ganze System, nicht nur das Modell.

### Der Mittelweg: offene Modelle aus deutschen Rechenzentren

Für viele Betriebe ist Weg 2 der realistischste. Ein Hoster ist ein Anbieter, der Rechenleistung in seinem Rechenzentrum vermietet. Du brauchst also keine eigene Hardware und bekommst trotzdem ein offenes Modell, das in Deutschland rechnet. Zwei Beispiele, keine Empfehlung: Der IONOS AI Model Hub bietet unter anderem gpt-oss-120b, Qwen3.8-27B und Mistral Small an, laut Anbieter gehostet in Deutschland. STACKIT hat mit AI Model Serving ein ähnliches Angebot in seiner Region Deutschland-Süd, unter anderem mit Gemma 4 und gpt-oss, und eine kostenlose Testphase von 30 Tagen nach Prüfung der Anmeldung.

Abgerechnet wird nach Nutzung, in sogenannten Tokens, also Textbausteinen. Bei IONOS kostet gpt-oss-120b 0,15 Euro pro Million Tokens für die Eingabe und 0,65 Euro für die Antwort. Geht man von einer Kundenanfrage mit rund 2.000 Tokens und einer Antwort mit 300 Tokens aus, kosten 1.000 solcher Anfragen etwa 50 Cent. Der Haken: Beide Angebote richten sich an Entwickler und liefern eine technische Schnittstelle, keine fertige Chat-Oberfläche. Für die Arbeit im Team braucht es noch eine Anwendung davor, die etwa ein IT-Dienstleister einrichtet. Für Betriebe mit eigener IT ist genau das ein Vorteil: Über die Schnittstelle lässt sich das Modell in eigene Programme einbauen.

### Und was ist mit DeepSeek?

Viele haben gelesen, dass Datenschützer vor DeepSeek warnen. Das stimmt, betrifft aber die App. Die Berliner Datenschutzbeauftragte hat sie im Juni 2025 bei Apple und Google als rechtswidrigen Inhalt gemeldet, weil der Dienst Nutzerdaten nach China übermittelt. Ein heruntergeladenes DeepSeek-Modell ist etwas anderes: Es besteht nur aus Zahlenwerten. Läuft es auf deinem Rechner oder bei einem deutschen Hoster, gehen deine Eingaben nicht an DeepSeek. Wie bei jedem Modell gilt trotzdem: Antworten zu heiklen Themen können vom Training geprägt sein, also prüfen.

## Reicht mein Rechner?

Das findest du in einer Minute heraus. Entscheidend ist der Arbeitsspeicher, bei Windows-Rechnern mit eigener Grafikkarte auch deren Speicher.

- **Windows:** Einstellungen öffnen, dann System und Info. Unter „Installierter RAM“ steht, wie viel Arbeitsspeicher du hast.
- **Mac:** Apple-Menü oben links, dann „Über diesen Mac“. Dort steht der Arbeitsspeicher.

Mit 16 GB kannst du kleine Modelle ausprobieren. Mehr Speicher heißt: größere Modelle, längere Texte, flüssigere Antworten. Viele Modelle gibt es zusätzlich in verkleinerten Fassungen, die weniger Speicher brauchen und etwas ungenauer arbeiten. Fürs erste Ausprobieren sind sie genau richtig. LM Studio zeigt vor dem Download an, ob ein Modell voraussichtlich auf deinen Rechner passt.

![Erklärbild: Drei Geräte. Ein Büro-Laptop ab 16 GB Arbeitsspeicher für kleine Modelle, eine Workstation mit 24 bis 32 GB und mehr für mittlere Modelle, ein Serverschrank im Rechenzentrum für große Modelle. Darunter, wo man den Arbeitsspeicher bei Windows und Mac nachschaut.](kmk-open-weights-e3.png "Orientierung, keine Kaufempfehlung. OpenAI nennt für gpt-oss-20b 16 GB Speicher.")

## Welches Modell, welche Lizenz?

Offene Modelle kommen längst nicht nur aus den USA. Mistral AI aus Frankreich gehört dazu, ebenso chinesische Anbieter wie Alibaba mit Qwen und DeepSeek. OpenAI und Google haben neben ihren geschlossenen Spitzenmodellen eigene offene Familien veröffentlicht: gpt-oss und Gemma.

Einige Beispiele, Stand 10. Dezember 2026, laut Angaben der Hersteller:

- **Frei nutzbar (Apache 2.0 oder MIT):** gpt-oss von OpenAI, Gemma 4 von Google, Ministral 3 von Mistral AI, Qwen3.8-27B von Alibaba, DeepSeek-V4.1-Flash
- **Eigene Lizenz mit Auflagen:** Mistral Large 4, Muse Spark Open von Meta, Ergo von Amazon, Kimi K3.1 Pro von Moonshot AI

Achte auf die Lizenz der konkreten Variante. Apache 2.0 und MIT erlauben fast alles, auch die kommerzielle Nutzung. Eigene Herstellerlizenzen haben Auflagen. Amazon, Meta und Mistral verlangen zum Beispiel eine gesonderte Vereinbarung von Firmen, die das Modell als Dienst an Dritte verkaufen, bei Amazon und Meta ab 20 Millionen US-Dollar Umsatz. Meta verlangt außerdem den Hinweis „Built with Muse Spark Open“ in Produkten mit seinem Modell. Für den Einsatz im eigenen Betrieb sind Modelle mit Apache- oder MIT-Lizenz die unkomplizierteste Wahl.

## Wofür sich ein erster Versuch eignet

Gut geeignet sind Aufgaben, bei denen die Daten sensibel sind und ein Mensch das Ergebnis ohnehin prüft. Vier ausgedachte Beispiele:

- **Schreinerei:** Eine Kundenanfrage in Stichpunkte und einen Angebotsentwurf verwandeln. Maße, Preise und Termine prüft der Meister.
- **Maschinenbauer:** Wartungsanleitungen durchsuchen und die Fundstelle anzeigen lassen. Der Techniker gleicht mit dem Original ab.
- **Steuerkanzlei:** Zuerst mit erfundenen Belegtexten üben, wie das Modell Angaben ordnet. Echte Mandantendaten erst, wenn Berufsgeheimnis und Freigabe geklärt sind.
- **Bäckerei:** Tortenbestellungen aus E-Mails in eine übersichtliche Liste bringen. Namen und Telefonnummern bleiben im Haus, Allergen-Angaben prüft die Fachkraft.

## Was kostet eine eigene KI?

Der Download ist kostenlos, der Betrieb nicht. Ein Beispiel mit frei angenommenen Zahlen für zehn Mitarbeitende:

![Erklärbild: Zwei Rechnungen für zehn Mitarbeitende. Cloud-Dienst 250 Euro im Monat. Eigener Rechner 332 Euro im Monat, davon 240 Euro IT-Betreuung als größter Posten.](kmk-open-weights-e4.png "Reines Rechenbeispiel mit angenommenen Werten. Mit vorhandener Hardware oder anderer Auslastung sieht die Rechnung anders aus.")

In diesem Beispiel ist der eigene Rechner teurer, vor allem wegen der IT-Betreuung. Wer schon passende Hardware hat oder sehr viel mit KI arbeitet, kommt auf andere Zahlen. Beim Mittelweg über einen deutschen Hoster zahlst du nur, was du nutzt, dafür kommt die Einrichtung einer Oberfläche dazu. Eine allgemeine Grenze, ab der sich eine eigene KI lohnt, gibt es nicht. Sie lohnt sich vor allem dort, wo ein konkreter Ablauf mit sensiblen Daten davon profitiert.

## Welcher Weg passt zu deinem Betrieb?

Es kommt weniger auf die Größe an als auf zwei Fragen: Wie vertraulich sind deine Daten, und wer kümmert sich um die Technik?

- **Kleiner Betrieb ohne heikle Daten, etwa die Bäckerei mit zwei Leuten:** Ein Online-Dienst mit Geschäftskonto bleibt meist der einfachste Weg. Ein lokales Modell lohnt sich zum Ausprobieren, nicht als Pflicht.
- **Betrieb mit vertraulichen Daten, etwa Steuerkanzlei, Ingenieurbüro oder Arztpraxis:** Hier lohnt sich der Offline-Test. Für den Alltag im Team ist ein offenes Modell bei einem deutschen Hoster oft realistischer als ein eigener Server.
- **Betrieb mit eigener IT, etwa das IT-Systemhaus mit 50 Leuten:** Deutscher Hoster oder eigener Server, angebunden über die Schnittstelle an eigene Programme. Hier passt der Aufwand am ehesten zu den Leuten, die schon da sind.

## Zum Ausprobieren: dein erster Offline-Test

```html
<div class="kmk-kurz" style="border:2px solid #111;border-left:10px solid #D7FF00;padding:18px 22px;margin:28px 0;background:#fff;color:#111"><p style="margin:0 0 12px;font-weight:700;font-size:13px;letter-spacing:3px;text-transform:uppercase;line-height:1.3">Der Offline-Test in vier Schritten</p><ol style="margin:0;padding:0;list-style:none;display:grid;gap:10px;line-height:1.5"><li style="margin:0;display:grid;grid-template-columns:30px 1fr;gap:10px;align-items:start"><span style="background:#D7FF00;font-weight:700;text-align:center;line-height:30px;height:30px">1</span><span>LM Studio von der offiziellen Website installieren. Ein Modell passend zum Arbeitsspeicher wählen, etwa gpt-oss-20b oder Gemma 4 in der 12B-Variante.</span></li><li style="margin:0;display:grid;grid-template-columns:30px 1fr;gap:10px;align-items:start"><span style="background:#D7FF00;font-weight:700;text-align:center;line-height:30px;height:30px">2</span><span>Das Modell vollständig herunterladen und in LM Studio laden. Die Dateien sind mehrere Gigabyte groß, das kann dauern.</span></li><li style="margin:0;display:grid;grid-template-columns:30px 1fr;gap:10px;align-items:start"><span style="background:#D7FF00;font-weight:700;text-align:center;line-height:30px;height:30px">3</span><span>Internetverbindung trennen. Dann nur mit erfundenen Daten arbeiten, zum Beispiel mit der Beispiel-Anfrage unten.</span></li><li style="margin:0;display:grid;grid-template-columns:30px 1fr;gap:10px;align-items:start"><span style="background:#D7FF00;font-weight:700;text-align:center;line-height:30px;height:30px">4</span><span>Das Ergebnis mit dem Original vergleichen. Dann dieselbe Aufgabe dem KI-Dienst stellen, den du schon nutzt, und beide Antworten nebeneinanderlegen.</span></li></ol></div>
```

```html
<div class="kmk-prompt"><p class="kmk-prompt__label">Beispiel zum Reinkopieren (erfundene Anfrage)</p><p class="kmk-prompt__text">„Fasse diese Anfrage in drei Stichpunkten zusammen: Was wünscht die Kundin, welches Budget, bis wann? Erfinde nichts dazu. Anfrage: Guten Tag, wir möchten unsere Küche erneuern. Die Wand ist 4,20 Meter lang, gern Eiche hell. Unser Budget liegt bei höchstens 18.000 Euro. Fertig sein sollte alles bis Ende März. Viele Grüße, Familie Albrecht“</p></div>
```

Klappt der Test, weißt du, dass das Modell lokal rechnet und wie gut es deine Aufgabe löst. Eine Sicherheitsfreigabe ist das noch nicht. Echte Daten kommen erst nach interner Freigabe ins Spiel.

## Worauf du vor dem Einsatz achtest

- **Datenschutz:** Auch bei lokalem Betrieb gelten die üblichen Regeln für personenbezogene Daten. Beim Hoster kommt ein Vertrag zur Auftragsverarbeitung dazu. Kläre mit deinem Datenschutzbeauftragten, welche Daten wohin fließen.
- **IT-Sicherheit:** Modelle und Programme nur aus offiziellen Quellen laden, aktuell halten und Netzwerkverbindungen kontrollieren.
- **Qualität:** Auch ein lokales Modell irrt sich. Bei wichtigen Inhalten prüft ein Mensch. Wie das geht, steht im Leitfaden [KI-Ergebnisse prüfen](https://www.kleinmittelki.de/ki-ergebnisse-pruefen-leitfaden/).
- **AI Act:** Offene Modelle sind nicht pauschal von den EU-Regeln ausgenommen. Was gilt, hängt vom Einsatzzweck ab. Die Pflicht, die KI-Kompetenz im Team zu fördern, gilt so oder so. Seit Sommer 2026 ist sie abgeschwächt: Statt Kompetenz sicherzustellen, müssen Betriebe sie fördern.

## Was das für den Mittelstand bedeutet

Nicht jeder Betrieb braucht eine eigene KI. Aber jeder sollte wissen, dass es sie gibt. Wer bisher auf KI verzichtet hat, weil vertrauliche Daten nicht in fremde Rechenzentren sollen, hat jetzt zwei echte Alternativen: ein kleines Modell im eigenen Haus oder ein offenes Modell bei einem deutschen Hoster. Und wer schon ChatGPT oder Claude nutzt, kann für einzelne sensible Abläufe eine offene KI danebenstellen.

Für mich sind offene Modelle eine der spannendsten Entwicklungen für kleine und mittlere Betriebe, gerade weil sie die Frage nach den Daten entschärfen. Man muss sie nur realistisch einschätzen: Ein Modell auf dem Bürorechner ersetzt kein Spitzenmodell. Aber es nimmt dir viele Alltagstexte ab, ohne dass etwas das Haus verlässt.

## Ein Gedanke zum Mitnehmen

Welche Aufgabe würdest du einer KI sofort geben, wenn die Daten dein Haus nicht verlassen müssten?

## Quellen

Abgerufen am 07.12.2026, zuletzt geprüft am 11.12.2026

- [Amazon: Introducing Amazon Ergo (01.12.2026)](https://www.aboutamazon.com/amazon-ergo)
- [Amazon: Ergo Open-Weights License](https://huggingface.co/Amazon-FMR/Ergo/blob/main/LICENSE.md)
- [Open Source Initiative: Open Source AI Definition 1.0](https://opensource.org/ai/open-source-ai-definition)
- [Stanford HAI: AI Index Report 2026, Technical Performance](https://hai.stanford.edu/ai-index/2026-ai-index-report/technical-performance)
- [Moonshot AI: Kimi K3.1 Pro](https://huggingface.co/moonshotai/Kimi-K3.1-Pro)
- [OpenAI: Introducing gpt-oss (05.08.2025)](https://openai.com/index/introducing-gpt-oss/)
- [IONOS: AI Model Hub](https://cloud.ionos.de/managed/ai-model-hub)
- [STACKIT: AI Model Serving](https://stackit.com/en/products/data-ai/stackit-ai-model-serving)
- [STACKIT-Dokumentation: Regions (EU01 Deutschland)](https://docs.stackit.cloud/platform/regions/)
- [Berliner Beauftragte für Datenschutz und Informationsfreiheit: Pressemitteilung zu DeepSeek (27.06.2025)](https://www.datenschutz-berlin.de/fileadmin/user_upload/pdf/publikationen/DSK/2025/20250627-BlnBDI-PM-DeepSeek.pdf)
- [LM Studio: Offline Operation](https://lmstudio.ai/docs/app/offline)
- [LM Studio: LM Studio is free for use at work (08.07.2025)](https://lmstudio.ai/blog/free-for-work)
- [Google: Gemma 4 Model Card](https://gemma.ai/models/gemma-4/model-card/)
- [Google DeepMind: Gemma 4](https://deepmind.google/models/gemma/gemma-4/)
- [Mistral AI: Mistral Large 4 is now open weight](https://mistral.ai/news/mistral-large-4-oss/)
- [Mistral AI: Ministral 3 (8B), Modellkarte](https://docs.mistral.ai/models/model-cards/ministral-3-8b-25-12)
- [Meta: Muse Spark Open, Modellkarte und Lizenz](https://huggingface.co/meta-models/Muse-Spark-Open-816B-A42B-NVFP4)
- [Alibaba: Qwen3.8-27B](https://huggingface.co/Qwen/Qwen3.8-27B)
- [DeepSeek: DeepSeek-V4.1-Flash-1017](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017)
- [EU-Kommission, AI Act Service Desk: Open-Source-KI-Modelle mit allgemeinem Verwendungszweck](https://ai-act-service-desk.ec.europa.eu/en/ai-act/faq/how-does-ai-act-apply-general-purpose-ai-models-released-open-source)
- [EU-Kommission, AI Act Service Desk: Artikel 4, KI-Kompetenz](https://ai-act-service-desk.ec.europa.eu/de/ai-act/article-4)
- [IHK Frankfurt am Main: Der neue KI-Omnibus, Verordnung (EU) 2026/1744](https://www.frankfurt-main.ihk.de/recht/uebersicht-alle-rechtsthemen/digitalisierung2/neue-ki-omnibus-verordnung-eu-2026-1744-7137020)
- [Datenschutzkonferenz: Orientierungshilfe KI und Datenschutz (Mai 2024)](https://www.datenschutzkonferenz-online.de/media/oh/20240506_DSK_Orientierungshilfe_KI_und_Datenschutz.pdf)
