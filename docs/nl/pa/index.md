---
app: pa
---

# PA, de Persoonlijke Assistent

PA geeft mensen met AOW en meerdere inkomstenbronnen een indicatieve prognose van hun
inkomstenbelasting over 2026. De app zet inkomsten en inhoudingen bij elkaar, laat zien of er
misschien iets bijbetaald moet worden en legt uit hoe dat komt.

De situatie waar PA voor is gemaakt, komt vaak voor. Iemand krijgt AOW en twee pensioenen, en elke
instantie past de loonheffingskorting toe. Dat mag maar bij één instantie, en elke instantie ziet
alleen haar eigen uitkering. Er wordt dan te weinig belasting ingehouden, en de rekening komt een
jaar later. PA laat dat al tijdens het jaar zien, met wat iemand eraan kan doen.

!!! warning "Een proefomgeving met voorbeeldgegevens"

    U logt niet in en u ziet geen echte gegevens. PA toont de verzonnen gegevens van een
    voorbeeldpersoon, en de belastingcijfers zijn niet bevestigd door de Belastingdienst. Vul dus
    niets in over uzelf en gebruik een uitkomst niet als advies.

## De twee sites

| Site | Branch | Wat er anders is |
| --- | --- | --- |
| [acc.pa.open-regels.nl](https://acc.pa.open-regels.nl){target="_blank" rel="noopener"} (acceptatie) | `acc` | Heeft de scenariokeuze en het feedbackformulier |
| [pa.open-regels.nl](https://pa.open-regels.nl){target="_blank" rel="noopener"} (stabiel) | `main` | Heeft die allebei niet |

Deze pagina's beschrijven de release op de acceptatiesite. Welke dat is, staat bovenaan elke
pagina. Bij onderdelen die de stabiele site niet heeft, staat **alleen acceptatie**.

## Waar vindt u wat?

- **Functies**: [de acht stappen](features/index.md), en wat PA wel en niet doet.
- **Handleidingen**: [een prognose maken](guides/forecast.md) met de voorbeeldpersoon.
- **Voor ontwikkelaars**: [de architectuur](developer/index.md) en hoe u PA zelf draait.
- **Naslag**: [de API](reference/api.md), [de beslissingen](reference/decisions.md) en
  [de begrippen](reference/glossary.md).
