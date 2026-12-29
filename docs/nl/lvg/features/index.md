---
app: lvg
---

# De pagina's

LVG heeft twee onderdelen in het menu van MijnOverheid: `Wonen` en `Toestemmingen`. Op een breed
scherm staat bovenaan elke pagina een kruimelpad, op een telefoon een link terug.

| Pagina | Adres | Wat erop staat |
| --- | --- | --- |
| `Wonen` | `/nl/wonen` | Drie kaarten: berichten over de buurt, `Ik ben woningeigenaar` en `Ik ben huurder` |
| `Koopwoningen` | `/nl/wonen/koopwoningen` | De [woningen](properties.md) die op naam van de eigenaar staan |
| De woning | `…/koopwoningen/<id>` | Het adres, en een samenvatting van de gegevens over gebouw, Kadaster, WOZ en energielabel |
| `Kadastrale gegevens` | `…/<id>/kadaster` | De gegevens en de kaart van het Kadaster |
| `WOZ-gegevens` | `…/<id>/woz` | De WOZ-waarde en hoe die is vastgesteld |
| `Energielabel` | `…/<id>/energielabel` | Het energielabel, en een link naar het advies als de woning een dak heeft |
| `Dakisolatie` | `…/energielabel/dakisolatie` | Het [advies over dakisolatie](insulation.md) |
| `Kies een aannemer` | `…/dakisolatie/aannemer` | De zes aannemers die u [om een offerte](consent.md) kunt vragen |
| `Welke gegevens mag … opvragen?` | `…/dakisolatie/toestemming` | Welke gegevens de aannemer mag ophalen, en hoe lang |
| `Toestemming geregistreerd` | `…/toestemming/<kenmerk>` | De bevestiging |
| `Mijn toestemmingen` | `/nl/toestemmingen` | [Elke toestemming](consents.md), actief of verlopen |
| De toestemming | `/nl/toestemmingen/<kenmerk>` | Wat er is gedeeld, het gebruik en de geschiedenis |
| `Toestemming intrekken?` | `…/<kenmerk>/intrekken` | De vraag voordat een toestemming wordt ingetrokken |
| `Toestemming ingetrokken` | `…/<kenmerk>/ingetrokken` | De bevestiging |

`Ik ben huurder` en een aantal links leiden naar `Nog niet beschikbaar`: die pagina's horen niet
bij LVG. Een onbekend adres toont `Pagina niet gevonden`. Het oude adres van het overzicht,
`/nl/wonen/beheer-gegevens`, leidt nog steeds naar `Toestemmingen`.

## Wat LVG niet doet

- **Het beslist niets in de browser.** De pagina's tonen de statussen, bedragen en keuzes die
  [de API](../reference/api.md) stuurt. Welke links en knoppen een pagina aanbiedt, bepaalt ook de
  API.
- **Het deelt geen gegevens.** Een toestemming wordt alleen in de proefomgeving vastgelegd, en
  later weer vergeten.
- **Het gaat over koopwoningen.** Voor huurwoningen is er een kaart, geen pagina's.
- **De teksten zijn deels voorlopig.** Waar het ontwerp een tekst nog als tijdelijk aanmerkt, vult
  LVG voorbeeldtekst in. Een aantal links naar een pdf leidt nergens heen.
