---
app: lvg
---

# Advies over dakisolatie

`Dakisolatie` laat zien wat isoleren van het dak kost en oplevert. De eigenaar vult niets in: de
gegevens van het dak komen uit de registers, en de berekening draait op een rekenkern, Operaton,
in [de beslissing `bereken_isolatie_opties`](../reference/decision.md).

## Uw dak nu

De eerste kaart toont de gegevens waarmee wordt gerekend: de huidige isolatie, de huidige
R-waarde, de dakoppervlakte en het daktype. Voor de voorbeeldwoning is dat `Glaswol, 100 mm`,
`2,8 m²·K/W`, `120 m²` en `Zadeldak`. De bronnen staan eronder: `Kadaster, BAG, LVG`.

## Ons advies

De beslissing berekent vier mogelijkheden: isoleren tot R 3,0, 4,0, 6,0 of 8,0. Ze adviseert de
laagste die in aanmerking komt voor de ISDE-subsidie.

- **Er is een advies:** een kader zegt dat, zoals `Wij adviseren isolatie tot R 8,0.`, met de reden
  `Dit is de goedkoopste keuze waarmee u subsidie kunt krijgen.` en de kosten, de subsidie, de
  kosten na subsidie, de besparing per jaar en de terugverdientijd.
- **Geen enkele komt in aanmerking:** `Geen van de mogelijkheden komt in aanmerking voor
  subsidie.`, gevolgd door wat elke keuze kost en oplevert.

`Alle mogelijkheden` zet de vier naast elkaar: als tabel op een breed scherm, als kaarten op een
telefoon. Een keuze die niets bespaart, toont `Geen besparing` in plaats van een terugverdientijd.

`Hoe hebben we dit berekend?` toont de cijfers waarmee is gerekend, zoals de gasprijs en de subsidie
per vierkante meter, de datum van de berekening, en de waarschuwing dat het een indicatie is: de
echte kosten hoort u van een aannemer.

![Het advies voor Voorbeeldlaan 73 B: isoleren tot R 8,0, met de vier mogelijkheden in een tabel](/images/lvg/dakisolatie.png){ width="640" loading="lazy" }

## Wat kunt u nu doen?

`Offerte aanvragen bij een aannemer` leidt naar [een aannemer kiezen](consent.md). De knop staat er
alleen als het advies berekend kon worden. Een link legt de ISDE-subsidie uit.

## Als het advies niet berekend kan worden

Antwoordt Operaton niet, of geeft het een antwoord waar de API niets mee kan, dan toont de pagina
`Advies niet beschikbaar` met `Wij kunnen het advies nu niet berekenen. Probeer het later
opnieuw.` De gegevens van het dak blijven staan, en in plaats van de knop staat er `U kunt nu geen
offerte aanvragen via deze pagina.` Er is geen reserveberekening.
