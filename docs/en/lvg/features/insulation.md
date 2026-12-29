---
app: lvg
---

# Roof insulation advice

`Dakisolatie` shows what insulating the roof would cost and save. The homeowner fills in
nothing: the roof data comes from the registers, and the calculation runs on a rule engine,
Operaton, in [the decision `bereken_isolatie_opties`](../reference/decision.md).

## Uw dak nu

The first card shows the data the calculation uses: the current insulation, the current R-value,
the roof area and the type of roof. For the example property that is `Glaswol, 100 mm`,
`2,8 m²·K/W`, `120 m²` and `Zadeldak`. The sources are named below: `Kadaster, BAG, LVG`.

## Ons advies

The decision calculates four options: insulating to R 3,0, 4,0, 6,0 or 8,0. It recommends the
lowest one that qualifies for the ISDE subsidy.

- **An option is recommended:** a box says so, such as `Wij adviseren isolatie tot R 8,0.`, with
  the reason `Dit is de goedkoopste keuze waarmee u subsidie kunt krijgen.` and its cost, subsidy,
  cost after subsidy, saving per year and payback time.
- **None qualifies:** `Geen van de mogelijkheden komt in aanmerking voor subsidie.`, followed by
  what each option costs and saves.

`Alle mogelijkheden` lists the four options side by side: as a table on a wide screen, as cards on
a phone. An option that saves nothing says `Geen besparing` instead of a payback time.

`Hoe hebben we dit berekend?` opens the figures the calculation uses, such as the gas price and
the subsidy per square metre, the date of the calculation, and the warning that it is an
indication: the real costs come from a contractor.

![The advice for Voorbeeldlaan 73 B: insulate to R 8,0, with the four options in a table](/images/lvg/dakisolatie.png){ width="640" loading="lazy" }

## Wat kunt u nu doen?

`Offerte aanvragen bij een aannemer` leads to [choosing a contractor](consent.md). The button is
there only when the advice could be calculated. A link explains the ISDE subsidy.

## When the advice cannot be calculated

If Operaton does not answer, or gives an answer the API cannot use, the page shows
`Advies niet beschikbaar` with `Wij kunnen het advies nu niet berekenen. Probeer het later
opnieuw.` The roof data stays visible, and instead of the button the page says
`U kunt nu geen offerte aanvragen via deze pagina.` There is no calculation in reserve.
