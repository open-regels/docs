---
app: pa
---

# De uitleg

## In vier stappen

Stap 6, `Uw belasting uitgelegd`, legt de prognose uit in gewone taal, met de bedragen van de persoon
zelf:

1. `Inkomsten worden samengevoegd`: PA kijkt naar alle inkomsten samen. Elke instantie ziet alleen
   haar eigen deel.
2. `Tarieven werken over het totaal`: een deel van het totaal valt onder een hoger tarief. Daar houdt
   geen enkele instantie rekening mee.
3. `Heffingskortingen kunnen afnemen`: hoe hoger het inkomen, hoe lager de kortingen. De instanties
   gaan uit van de volle korting.
4. `Voorheffingen worden verrekend`: wat al is ingehouden, gaat eraf.

Is er geen uitkomst berekend, dan staan dezelfde vier stappen er zonder de bedragen van de persoon.

## De gegevens en de regels

Onder `Gebruikte gegevens en regels` staat alles wat bij de uitkomst hoort:

| Onderdeel | Wat erin staat |
| --- | --- |
| `Berekening` | Een kenmerk, het belastingjaar, de status, de versie van de regels en de set met cijfers |
| `Gebruikte gegevens` | Elk gebruikt gegeven, met de bron, de peildatum en of iemand het zelf heeft opgegeven |
| `Toegepaste regels` | Elke [regel](../reference/decisions.md), met wat die doet, de uitkomst en de wettelijke grondslag |
| `Gebruikte bedragen en percentages` | Elk [cijfer voor 2026](../reference/parameters.md), waar het vandaan komt en of het nog bevestigd moet worden |

Met dezelfde gegevens en dezelfde versie van de regels komt er altijd hetzelfde uit. Bij de bedragen
en uitkomsten komt geen generatieve AI kijken.
