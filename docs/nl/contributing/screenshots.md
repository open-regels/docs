# Schermafbeeldingen

Een script maakt de schermafbeeldingen op de acceptatiesite van de applicatie zelf. Zo laten ze de
release zien die de pagina's beschrijven, en zijn ze na elke release opnieuw te maken.

## Waar alles staat

| Wat | Waar |
| --- | --- |
| De afbeeldingen | `docs/images/<app>/`, één keer voor beide talen |
| De lijst: welke pagina's, met welke stappen | `docs/data/screenshots.json` |
| Het script | `scripts/screenshots.py` |

## Opnieuw maken

Installeer eenmalig wat het script nodig heeft, met de virtuele omgeving actief:

```bash
pip install playwright==1.65.3
python -m playwright install chromium
```

Werk daarna eerst [het versieoverzicht](versions.md) bij, en draai dan:

```bash
python scripts/screenshots.py pa --dry-run   # alle stappen doen, niets opslaan
python scripts/screenshots.py pa
```

Werkt een stap niet, of draait op de site een andere build dan in het versieoverzicht staat? Dan stopt
het script en blijven alle afbeeldingen zoals ze waren. Een veranderde knop valt dus hier al op, en niet
pas bij een lezer. Bekijk de nieuwe afbeeldingen voordat u ze commit, en controleer de tekst eromheen.

Alleen de inhoud van de pagina komt op de foto, niet de gele balk. Het script verstuurt nooit feedback,
want dat zou een echt werkitem opleveren.

## Een afbeelding toevoegen

Zet een bestandsnaam in de lijst, met de stappen die een bezoeker zou doen:

| Stap | Wat die doet |
| --- | --- |
| `["open", "/"]` | Opent een pagina |
| `["scenario", "…"]` | Kiest een voorbeeldsituatie in de gele balk |
| `["fill", "label", "waarde"]` | Vult een veld in |
| `["choose", "label"]` | Kiest een keuzerondje |
| `["click", "tekst"]` | Drukt op een knop of link |
| `["see", "tekst"]` | Wacht tot de tekst op de pagina staat. Altijd de laatste stap |

Het venster is 900 pixels breed. Past een pagina van een applicatie daar niet in, geef die
applicatie dan een eigen `"width"` naast haar `"shots"`, zoals `1280`, van 375 tot 1920.

Gebruik alleen voorbeeldwaarden. Toon de afbeelding in beide talen op dezelfde pagina, en beschrijf in
woorden wat er belangrijk aan is:

```markdown
![De prognosepagina: € 10.635,49 te betalen](/images/pa/prognose.png){ width="640" loading="lazy" }
```

Het bouwen stopt als een afbeelding ontbreekt, geen beschrijving heeft, niet in de lijst staat of maar in
één taal wordt getoond. Dat gebeurt ook als een afbeelding nergens wordt gebruikt.
