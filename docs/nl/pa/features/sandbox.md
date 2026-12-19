---
app: pa
---

# De proefomgeving

De gele balk bovenaan elke pagina hoort bij de proefomgeving, niet bij de app. In de balk staat
`Proefomgeving · voorbeeldgegevens`, met de build die nu draait.

## Wat is echt en wat niet?

| Onderdeel | In PA |
| --- | --- |
| De persoon, de inkomsten en de inhoudingen | Verzonnen. Ze komen uit nagebootste bronnen met de namen van de BRP, de SVB, de Belastingdienst en de UWV Polisadministratie |
| Inloggen | Is er niet |
| De berekening | Echt: de regels draaien op een rekenkern, Operaton |
| De cijfers voor 2026 | Komen uit publicaties van de Belastingdienst en uit het ontwerp, maar zijn nog niet bevestigd |
| Versie 2026.1 van de regels | Verzonnen, om te laten zien [hoe u twee versies vergelijkt](explanation.md#de-versies-van-de-regels). PA gebruikt die alleen voor de vergelijking |
| Het feedbackformulier (alleen acceptatie) | Echt: wat u verstuurt, wordt bewaard |

## De voorbeeldsituaties

Op de acceptatiesite staat in de balk de keuzelijst `Scenario:`, met vier situaties.

| Keuze | Wat er anders is | Status |
| --- | --- | --- |
| `Loonheffingskorting bij meer instanties` | De standaardkeuze. Drie instanties passen de korting toe | `INDICATIEF` |
| `Loonheffingskorting bij één instantie` | Alleen de SVB past hem toe. Er is dan nog steeds iets te betalen | `INDICATIEF` |
| `Loonheffingskorting onbekend` | Bij één instantie is het niet bekend | `INDICATIEF` |
| `Loonheffing ontbreekt` | Eén instantie gaf niet door wat zij inhield | `NIET BEREKENBAAR` |

De keuzelijst is er **alleen op acceptatie**. De stabiele site toont altijd de eerste situatie.

## Wat PA onthoudt

Wat u invult, hoort bij één tabblad en één voorbeeldsituatie. De browser bewaart alleen een
willekeurig nummer voor het tabblad en de naam van de gekozen situatie. Wat u invult, staat in het
geheugen van de server en niet in een database. Het kan dus ook eerder verdwijnen dan u verwacht.

Met `Opnieuw beginnen` in de balk krijgt het tabblad een nieuw nummer en gaat u terug naar het begin.
Ook een nieuw tabblad begint leeg.
