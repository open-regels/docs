---
app: pa
---

# De beslissingen

De regels staan in `dmn/pa_prognose_2026.dmn`: achttien beslissingen, allemaal geschreven in FEEL. De codes
F01 tot en met F12 komen uit het functioneel ontwerp. In de app staan ze onder
`Gebruikte gegevens en regels`.

Samen hebben de regels een versienummer, nu `2026.2`. Dat is de version tag van `pa_prognose_2026`.
[Een nieuwe versie](../developer/decisions.md) geldt zodra die is gepubliceerd.

## De regels

| Regel | Beslissing | Wat die doet | Wettelijke grondslag, zoals de app die toont |
| --- | --- | --- | --- |
| F01 | `belastingplicht_en_scope` | Of iemand hoort bij de groep waar PA voor is | Wet IB 2001, art. 2.1 e.v. |
| F02 | `tariefgroep` | Of iemand het hele jaar de AOW-leeftijd heeft, en waar de eerste schijf eindigt | Wet IB 2001, art. 2.10/2.10a; AOW |
| F03 | `kwalificatie_inkomstenbronnen` | In welke box elke inkomstenbron valt | Wet IB 2001, art. 3.1 & 3.100 e.v. |
| F04 | `belastbaar_inkomen` | Belastbaar inkomen, verzamelinkomen en het inkomen voor de Zvw | Wet IB 2001, art. 2.17 & 3.1 |
| F05 | `belasting_box1` | Belasting en premies in box 1 | Wet IB 2001, art. 2.10 / 2.10a |
| F06 | `algemene_heffingskorting` | De algemene heffingskorting | Wet IB 2001, art. 8.10 |
| F07 | `ouderenkorting` | De ouderenkorting | Wet IB 2001, art. 8.17 |
| F08 | `alleenstaandeouderenkorting` | De alleenstaandeouderenkorting | Wet IB 2001, art. 8.18 |
| F09 | `voorheffingen` | Telt de inhoudingen op en laat een dubbel aangeleverde bron weg | Wet IB 2001, Wet LB 1964 & Zvw |
| F10 | `verwacht_saldo` | Het saldo voor de mogelijkheden A, B en C | Wet IB 2001 & Zvw systematiek |
| F11 | `meervoudige_loonheffingskorting` | Of de korting bij meer dan één instantie aanstaat | Wet LB 1964, art. 22/23 |
| F12 | `berekeningsstatus` | De status, de redenen en wat er ontbreekt | Functionele kwaliteitsregel |

Zes beslissingen hebben geen eigen code: `parameters_2026` (de [cijfers](parameters.md)),
`arbeidskorting`, `toepasbare_heffingskortingen`, `bijdrage_zvw`, `acties` (wat iemand kan doen) en
`pa_prognose_2026`, die alles samenbrengt.

## Afronden

Elk onderdeel wordt afgerond op centen; een halve cent gaat omhoog. Een totaal is de som van afgeronde
onderdelen. Buiten het model wordt niet opnieuw afgerond.

## Hoe de status wordt bepaald

De eerste regel die van toepassing is, telt.

1. **`NIET_BEREKENBAAR`**: iemand hoort niet bij de groep, heeft niet het hele jaar de AOW-leeftijd, of er
   ontbreekt een verplicht gegeven. Ook als een saldo om een andere reden niet te berekenen is.
2. **`INDICATIEF`**: de cijfers zijn niet bevestigd, iemand heeft zelf een bron opgegeven, van een instantie
   is de loonheffingskorting onbekend, de lijst met inkomsten is niet bevestigd, of er ontbreekt een gegeven
   dat niet verplicht is.
3. **`BEREKEND`**: niets van dit alles.

## De invoer

Ook de codes D02 tot en met D22 komen uit het functioneel ontwerp.

| Code | Wat het is | Als het ontbreekt |
| --- | --- | --- |
| D02, D03, D04 | Geboortedatum, woonland voor de belasting, begin van de AOW | Geen prognose |
| D05 | De inkomstenbronnen. Voor elke bron: | Geen prognose |
| D06, D07, D09 | Soort inkomsten, begindatum, wie de belasting inhoudt | Geen prognose |
| D08 | Einddatum | Betekent: geen einddatum |
| D10 | Status van de loonheffingskorting | Geen prognose. Zegt de instantie of de persoon dat het onbekend is: `INDICATIEF` |
| D11, D12 | Bruto ontvangen, en nog verwacht | Geen prognose |
| D13 | Bijzondere uitkeringen, zoals vakantiegeld | – |
| D14, D15 | Ingehouden loonheffing en bijdrage Zvw | Geen prognose |
| D17, D18, D19 | Inkomen uit box 2 en box 3, aftrekposten | `INDICATIEF`, en niet meegeteld |
| D20 | Fiscale partner | Wordt niet gebruikt in de berekening |
| D21 | AOW voor alleenstaanden | `INDICATIEF`, en de korting telt niet mee |
| D22 | Al betaalde voorlopige aanslag | `INDICATIEF`, en niet meegeteld |

Ook de verwachte inhoudingen voor de rest van het jaar gaan mee. Bij een lijfrente die iemand zelf opgeeft,
schat regel F09 die.
