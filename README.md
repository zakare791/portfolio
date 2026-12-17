# Portfolio (Jekyll)

    bundle install
    bundle exec jekyll serve

Dann im Browser: http://localhost:4000

## Inhalte

- Neues Projekt: Datei in `_projects/` anlegen (Vorlage: `kurzfilm-titel.md`). Credits, Festivals und Pressestimmen stehen im Front Matter.
- Neuer Blogbeitrag: Datei `_posts/JJJJ-MM-TT-titel.md` mit `title:` im Front Matter.
- Bilder im Text: `{% include figure.html src="..." alt="..." caption="..." size="wide" %}` (size: weglassen = Textbreite, `wide`, `full`).
  Galerie: Liste `stills:` im Front Matter, dann `{% include gallery.html images=page.stills %}`.

## Bilder optimieren

1. Originale nach `assets/img/originals/` legen (Namen ohne Punkt und Leerzeichen).
2. `pip install pillow`, dann `python3 scripts/optimize_images.py`.
3. Im Inhalt den Namen ohne Endung angeben, z. B. `thumb: /assets/img/mein-film`.
   Das Skript erzeugt WebP-Größen, ein Vorschaubild für Link-Vorschauen und `_data/images.json`.
   Die erzeugten Dateien und die JSON-Datei mit ins Repo committen. Die Originale werden nicht veröffentlicht.

## Vor dem Veröffentlichen

- In `_config.yml` `url` eintragen (z. B. `https://deinname.github.io`). Ohne sie fehlen Sitemap-Adressen und Social-Media-Vorschau.
- E-Mail-Adresse: in `_config.yml` unter `email:` eintragen. Sie wird auf Kontaktseite und Impressum als HTML-Zeichencodes ausgegeben (braucht einen Build mit Plugins, z. B. den GitHub-Actions-Workflow).
- Optional ein Standard-Vorschaubild als `og_image` angeben.
- Favicon (`assets/img/favicon.svg`), Impressum und Datenschutz durch eigene Inhalte ersetzen.
