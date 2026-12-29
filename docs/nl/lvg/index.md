---
app: lvg
---

# LVG, MijnOverheid Wonen

LVG is een werkende versie van de pagina's "Wonen" die Logius in MijnOverheid gaat publiceren. Een
huiseigenaar ziet daar de eigen woningen, met de gegevens die de overheid erover heeft: het
Kadaster, de WOZ-waarde en het energielabel. Er is advies over dakisolatie, en de eigenaar kiest
welke van die gegevens een aannemer mag ophalen voor een offerte. Onder `Toestemmingen`, een eigen
onderdeel in het menu van MijnOverheid, staat elke gegeven toestemming, en die is daar ook in te
trekken.

De pagina's worden later overgezet naar de code van MijnOverheid. LVG laat zien hoe ze werken, met
de gegevens en de beslissingen erachter.

!!! warning "Een proefomgeving met voorbeeldgegevens"

    U logt niet in en u ziet geen echte gegevens. LVG toont de verzonnen gegevens van een
    voorbeeldeigenaar, `R. Janssen`, en het kader van MijnOverheid om de pagina's heen is
    nagebootst. Een toestemming die u hier geeft, komt bij geen enkel bedrijf aan. Vul dus niets in
    over uzelf.

## De sites

| Site | Branch | Wat er anders is |
| --- | --- | --- |
| [acc.lvg.open-regels.nl](https://acc.lvg.open-regels.nl){target="_blank" rel="noopener"} (acceptatie) | `acc` | Heeft het feedbackformulier. De titel in het tabblad begint met `ACC · ` |
| [lvg.open-regels.nl](https://lvg.open-regels.nl){target="_blank" rel="noopener"} (stabiel) | `main` | Heeft geen feedbackformulier |
| [toestemming.open-regels.nl](https://toestemming.open-regels.nl){target="_blank" rel="noopener"} | `main` | De wireframes van de toestemmingspagina's, als tekeningen. Niet de app |

Beide sites van de app hebben de keuze tussen voorbeeldsituaties en `Opnieuw beginnen`, en elke
site heeft een eigen voorbeeldkaart voor een gedeelde link. [Wat er per site verschilt](developer/deployment.md#wat-er-per-site-verschilt)
is bewust zo ingericht: testers sturen feedback vanaf de acceptatiesite, en de stabiele site toont
de pagina's zoals ze zijn uitgebracht.

Deze pagina's beschrijven de release op de acceptatiesite. Welke dat is, staat bovenaan elke
pagina. Bij onderdelen die de stabiele site niet heeft, staat **alleen acceptatie**.

## Waar vindt u wat?

- **Functies**: [de pagina's](features/index.md), van `Wonen` tot `Toestemmingen`.
- **Handleidingen**: [advies krijgen en toestemming geven](guides/insulation.md) met de
  voorbeeldeigenaar.
- **Voor ontwikkelaars**: [de architectuur](developer/index.md) en hoe u LVG zelf draait.
- **Naslag**: [de API](reference/api.md), [de beslissing](reference/decision.md) en
  [de begrippen](reference/glossary.md).
