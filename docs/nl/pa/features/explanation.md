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

## De versies van de regels

PA rekent altijd met de versie van de regels die als huidige versie is gepubliceerd. De link
`Versies van de rekenregels`, onder `Berekening`, brengt u naar een pagina met elke gepubliceerde
versie: het nummer, de datum en wat er is veranderd. Met `Vergelijk met de huidige versie` ziet u de
prognose met die versie naast de huidige.

Er zijn twee versies:

- **2026.2** is de huidige versie.
- **2026.1** is een verzonnen voorbeeld, zonder bijdrage Zvw over de eerste € 10.000 inkomen. Voor de
  voorbeeldpersoon met de lijfrente staat er dan € 10.150,49 te betalen in plaats van € 10.635,49.

De regels van 2026.1 hebben nooit gegolden. Dat staat ook boven de bedragen:
`Versie 2026.1 is een fictief voorbeeld. Deze regels hebben nooit gegolden. Gebruik deze bedragen niet.`

![De pagina Versies van de rekenregels: de kaarten van versie 2026.2 en 2026.1, met daaronder een tabel met € 10.635,49 en € 10.150,49 te betalen](/images/pa/regelversies.png){ width="640" loading="lazy" }
