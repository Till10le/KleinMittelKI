#!/usr/bin/env python3
"""Rendert ein bildhaftes Erklärbild (eigenständige HTML-Seite) als PNG.

    python3 tools/erklaerbild.py entwuerfe/<slug>/g1-erklaerbild.html --out entwuerfe/<slug>/kmk-<thema>-g1.png

Erklärbilder zeigen ein konkretes Beispiel aus dem Betrieb (Plakat, Rechnung, Formular, Werkstück …) als einfache
Illustration und machen sichtbar, was passiert. Der Rahmen folgt der CI (Skill kmk-ci-grafik, Abschnitt
„Erklärbilder mit Beispielmotiv“): Kicker mit Lime-Strich, Titel als Aussage, eckig, keine Schatten am Rahmen,
Fußzeile mit „Vereinfachte Darstellung …“ und kleinmittelki.de, Lime-Kante unten.

Die Seite legt ihre Größe über body{width;height} in CSS-Pixeln fest und lädt die Schriften aus assets/fonts
(relativer Pfad ../../assets/fonts/…). Ausgabe in doppelter Auflösung. Vorbild:
entwuerfe/nano-banana-3-bildbearbeitung-kmu/g1-erklaerbild.html. Danach das PNG ansehen!
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("html")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    src = Path(a.html).resolve()
    out = Path(a.out).resolve()
    inhalt = src.read_text(encoding="utf-8")
    for pflicht, name in (("kicker", "Kicker"), ("<h1", "Titel"), ("kleinmittelki.de", "Fußzeile mit kleinmittelki.de"),
                          ("Vereinfachte Darstellung", "Hinweis „Vereinfachte Darstellung“")):
        if pflicht not in inhalt:
            sys.exit(f"FEHLER: {name} fehlt (Skill kmk-ci-grafik, Erklärbilder).")
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1200, "height": 800}, device_scale_factor=2)
        pg.goto(src.as_uri())
        pg.evaluate("document.fonts.ready")
        w, h = pg.evaluate("[document.body.offsetWidth, document.body.offsetHeight]")
        pg.set_viewport_size({"width": w, "height": h})
        pg.wait_for_timeout(300)
        pg.screenshot(path=str(out))
        b.close()
    print(f"Erklärbild: {out} ({w * 2} × {h * 2} px). Jetzt ansehen!")


if __name__ == "__main__":
    main()
