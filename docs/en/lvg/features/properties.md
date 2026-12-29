---
app: lvg
---

# Your properties

## Wonen

The first page has three cards, each with its source: `Berichten over uw Buurt` from the
Officiële Bekendmakingen, `Ik ben woningeigenaar` and `Ik ben huurder`. Which cards appear is the
API's decision.

## Koopwoningen

`Koopwoningen` lists the properties registered in the owner's name in the Basisregistratie
Kadaster, under `Uw gebouwen:`. Each row shows the address, the energy label, and the type and
year of building, such as `Koopwoning, 1990`.

- **One property:** the page opens that property at once, and `Koopwoningen` does not appear in
  the history of the browser.
- **No property:** `U heeft geen koopwoning op uw naam staan.`, with a link to contact the
  Kadaster.

Questions and answers, `Veelgestelde vragen`, follow the list.

## One property

The page of a property is named after its address, such as `Voorbeeldlaan 73 B`. It has four
parts, each with the data LVG received:

| Part | What it shows |
| --- | --- |
| `Basisregistratie Adressen en Gebouwen (BAG)` | Address, year of building, use, floor area and the BAG object |
| `Kadastrale gegevens` | The cadastral reference and size, and a link to the land registry page |
| `WOZ-gegevens` | The WOZ value and its reference date, each explained, and a link to the WOZ page |
| `Energielabel` | The label on its scale and the date it was recorded, and a link to the label page |

When a source does not answer, its part says `Deze gegevens zijn nu niet beschikbaar.` and the
others are shown as usual. Below the parts, a link leads to `Toestemmingen`.

![The page of Voorbeeldlaan 73 B with its BAG, land registry, WOZ and energy label data](/images/lvg/woning.png){ width="640" loading="lazy" }

## The land registry, the WOZ value and the energy label

- **`Kadastrale gegevens`**: the cadastral map, the purchase price, public restrictions and
  buildings. Five products the Kadaster sells, such as the mortgage, link to `Bestel bij het
  Kadaster`. Aerial and panoramic photos and the Kadaster's contact details follow.
- **`WOZ-gegevens`**: the WOZ value, its reference date, the land area, the object number and
  type, each with an explanation. The municipality is the contact.
- **`Energielabel`**: the label, the dates it was registered and recorded, until when it is valid,
  and a link to the ISDE subsidy at RVO. When the property has a roof, a card `Uw woning
  verduurzamen` links to [the roof insulation advice](insulation.md).

### An expired label

An energy label is valid for a fixed period. When that has passed, the label page says so above
the label:

> `Dit energielabel is niet meer geldig.` `Verkoopt of verhuurt u uw woning? Dan heeft u een nieuw
> energielabel nodig. Een EP-adviseur maakt het nieuwe label voor u.`

The date it was valid until gets the mark `Niet meer geldig`. The API decides this by comparing
that date with today. In the sandbox, the label of `Regenboogweg 9` has expired; it is one of
[three properties](sandbox.md#the-example-situations).

![The energy label of Regenboogweg 9 with the notice that it is no longer valid](/images/lvg/energielabel-verlopen.png){ width="640" loading="lazy" }
