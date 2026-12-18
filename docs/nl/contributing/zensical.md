# Gebouwd met Zensical

Deze site draait op [Zensical](https://zensical.org/) 0.1.6, de opvolger van Material for
MkDocs, van hetzelfde team. De site is ook een proef voor de IOU-architectuursite, die vóór
mei 2027 van MkDocs af moet
([iou-architectuur#129](https://github.com/sgort/iou-architectuur/issues/129)). Op deze
pagina staat wat we hebben ontdekt.

## Wat waarvoor in de plaats komt

| Op de MkDocs-site | Hier |
| --- | --- |
| `mkdocs-static-i18n` bouwt beide talen | Twee configuraties, één per taal, die na elkaar worden gebouwd |
| Een Python-hook geeft het versieoverzicht door aan de templates | `scripts/build.py` voegt het overzicht vóór het bouwen aan beide configuraties toe |
| Een script in de browser vult de statustabel | Een template schrijft de tabel tijdens het bouwen |

## Wat we hebben ontdekt

- **Eén taal per project.** Zensical bouwt één taal tegelijk. De taalknop komt uit
  `extra.alternate` en verwijst naar vaste adressen. Onze versie van
  `partials/alternate.html` zet het adres van de huidige pagina erachter, zodat u op dezelfde
  pagina blijft.
- **`zensical serve` toont één taal.** De taalknop werkt dan niet. Daarom toont
  `scripts/serve.py` beide talen.
- **De volgorde telt.** Bij het bouwen wordt de uitvoermap eerst geleegd. De Nederlandse site
  staat binnen de Engelse, dus Engels gaat voor.
- **De uitvoer moet onder de configuratie staan.** Zensical weigert een `site_dir` buiten de
  map van het configuratiebestand. De gegenereerde configuraties staan daarom in de hoofdmap
  van het project. Git negeert ze.
- **Templates kunnen onze gegevens lezen.** Ze draaien op MiniJinja, dat geen Python kan
  aanroepen, maar `page.meta` en `config.extra` werken net als in MkDocs.
- **Gedeelde bestanden kunnen in de themamap staan.** Zensical kopieert een stylesheet uit
  `overrides/` naar de site, dus beide talen gebruiken hetzelfde bestand.
- **`--strict` vindt kapotte links.** Een link naar een `.md`-bestand dat niet bestaat, stopt het
  bouwen. Het menu controleert Zensical niet. Dat doet onze eigen controle.
- **Diagrammen komen van een andere site.** Op pagina's met een diagram wordt Mermaid geladen
  van `unpkg.com`. Het beveiligingsbeleid van de site moet dat adres dus toestaan.

## Wat we hebben gekozen

- **Geen directe navigatie (`navigation.instant`).** De taalknop staat in de kop en moet bij
  de huidige pagina passen.
- **Eén 404-pagina, in beide talen.** Azure Static Web Apps kent één 404-pagina per site.

## Nog niet geprobeerd

- `git-revision-date-localized`, voor de datums van een pagina. Volgens Zensical wordt die
  ondersteund.
- Snippets en afkortingen uit een gedeeld bestand.
- De andere hooks van de IOU-site: `kpi_charts.py`, `code_glyphs.py` en `process_control.py`.
