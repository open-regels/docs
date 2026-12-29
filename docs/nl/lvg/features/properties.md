---
app: lvg
---

# Uw woningen

## Wonen

De eerste pagina heeft drie kaarten, elk met de bron: `Berichten over uw Buurt` uit de Officiële
Bekendmakingen, `Ik ben woningeigenaar` en `Ik ben huurder`. Welke kaarten er staan, bepaalt de
API.

## Koopwoningen

`Koopwoningen` toont onder `Uw gebouwen:` de woningen die in de Basisregistratie Kadaster op naam
van de eigenaar staan. Bij elke woning staan het adres, het energielabel, en het soort woning met
het bouwjaar, zoals `Koopwoning, 1990`.

- **Eén woning:** de pagina opent die woning meteen, en `Koopwoningen` komt niet in de geschiedenis
  van de browser.
- **Geen woning:** `U heeft geen koopwoning op uw naam staan.`, met een link om contact op te nemen
  met het Kadaster.

Onder de lijst staan `Veelgestelde vragen`.

## Eén woning

De pagina van een woning heet naar het adres, zoals `Voorbeeldlaan 73 B`. Er staan vier delen op,
elk met de gegevens die LVG kreeg:

| Deel | Wat erin staat |
| --- | --- |
| `Basisregistratie Adressen en Gebouwen (BAG)` | Adres, bouwjaar, gebruiksdoel, oppervlakte en het verblijfsobject |
| `Kadastrale gegevens` | De kadastrale aanduiding en grootte, en een link naar de pagina van het Kadaster |
| `WOZ-gegevens` | De WOZ-waarde en de waardepeildatum, elk met uitleg, en een link naar de WOZ-pagina |
| `Energielabel` | Het label op de schaal en de opnamedatum, en een link naar de pagina van het label |

Antwoordt een bron niet, dan staat in dat deel `Deze gegevens zijn nu niet beschikbaar.` De andere
delen staan er gewoon. Onder de delen leidt een link naar `Toestemmingen`.

![De pagina van Voorbeeldlaan 73 B met de gegevens uit de BAG, het Kadaster, de WOZ en het energielabel](/images/lvg/woning.png){ width="640" loading="lazy" }

## Het Kadaster, de WOZ-waarde en het energielabel

- **`Kadastrale gegevens`**: de kadastrale kaart, de koopsom, publiekrechtelijke beperkingen en de
  bebouwing. Vijf producten die het Kadaster verkoopt, zoals de hypotheek, linken naar `Bestel bij
  het Kadaster`. Daarna volgen luchtfoto's, panoramafoto's en de contactgegevens van het Kadaster.
- **`WOZ-gegevens`**: de WOZ-waarde, de waardepeildatum, de grondoppervlakte, het objectnummer en
  het soort object, elk met uitleg. De gemeente is het aanspreekpunt.
- **`Energielabel`**: het label, de registratie- en opnamedatum, tot wanneer het geldig is, en een
  link naar de ISDE-subsidie bij RVO. Heeft de woning een dak, dan linkt de kaart `Uw woning
  verduurzamen` naar [het advies over dakisolatie](insulation.md).

### Een verlopen label

Een energielabel is een vaste periode geldig. Is die voorbij, dan staat dat boven het label:

> `Dit energielabel is niet meer geldig.` `Verkoopt of verhuurt u uw woning? Dan heeft u een nieuw
> energielabel nodig. Een EP-adviseur maakt het nieuwe label voor u.`

Bij de datum tot wanneer het geldig was, staat `Niet meer geldig`. De API beslist dat door die
datum met vandaag te vergelijken. In de proefomgeving is het label van `Regenboogweg 9` verlopen;
dat is een van [drie woningen](sandbox.md#de-voorbeeldsituaties).

![Het energielabel van Regenboogweg 9 met de melding dat het niet meer geldig is](/images/lvg/energielabel-verlopen.png){ width="640" loading="lazy" }
