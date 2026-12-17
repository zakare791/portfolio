---
title: Kurzfilm-Titel
published: false
description: Kurzfilm (Drama, 12 Min.). Platzhaltertext für die Seitenbeschreibung in Suchmaschinen und Link-Vorschauen.
year: 2026
role: Regie, Drehbuch
genre: Drama
length: 12 Min.
thumb: /assets/img/placeholder.svg
alt: Standbild aus dem Film
vimeo: "123456789"
credits:
  - role: Regie
    name: Dein Name
  - role: Drehbuch
    name: Dein Name
  - role: Kamera
    name: Name Nachname
  - role: Schnitt
    name: Name Nachname
  - role: Musik
    name: Name Nachname
festivals:
  - name: Beispiel-Kurzfilmfestival
    year: 2026
    note: Official Selection
  - name: Beispiel-Filmpreis
    year: 2026
    note: Publikumspreis
press:
  - quote: Ein kurzer Satz aus einer Kritik als Platzhalter.
    source: Beispiel-Magazin
    url: https://example.com
stills:
  - src: /assets/img/placeholder.svg
    alt: Still 1
    caption: Still 1
  - src: /assets/img/placeholder.svg
    alt: Still 2
    caption: Still 2
  - src: /assets/img/placeholder.svg
    alt: Still 3
    caption: Still 3
---
Kurze Beschreibung des Films in zwei bis drei Sätzen. Worum geht es, wie ist er entstanden, wo lief er?

Weitere Infos wie Festivals, Crew oder Stills kannst du hier in Markdown ergänzen.

{% include figure.html src="/assets/img/placeholder.svg" alt="Standbild aus dem Film" caption="Textbreite: Standbild (Platzhalter)." %}

{% include figure.html src="/assets/img/placeholder.svg" alt="Breites Standbild" caption="Breit: breiter als die Textspalte." size="wide" %}

{% include gallery.html images=page.stills %}
