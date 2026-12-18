---
app: pa
---

# De beslissingen wijzigen

Alle regels en cijfers staan in één bestand, `dmn/pa_prognose_2026.dmn`. De API roept daarin één
beslissing aan, `pa_prognose_2026`, en die roept de andere aan. [Wat elke beslissing
doet](../reference/decisions.md), staat in de naslag.

## De stappen

1. Wijzig het model.
2. **Valideer het**: `npm run validate:dmn` stuurt het naar de Linked Data Explorer. Fouten houden een
   deployment tegen, waarschuwingen niet.
3. **Deploy het naar uw eigen rekenkern**: `bash scripts/deploy-dmn-local.sh`. Het script valideert
   eerst en weigert elke andere rekenkern.
4. **Test het**: `npm run test:dmn`.
5. Is een uitkomst met opzet veranderd, [vernieuw dan de bewaarde
   sporen](testing.md#de-beslissingen-testen).
6. Geeft het model een nieuwe reden, actie of een nieuw cijfer? Zet de tekst erbij in
   `api/src/mock/teksten.js`. Ontbreekt er een, dan faalt een test van de API.

De eigenaar deployt naar de gedeelde rekenkern, `operaton.open-regels.nl`, met
`scripts/deploy-dmn-public.sh`. Beide sites gebruiken die. Een nieuwe versie daar raakt dus ook de
stabiele site. De API leest welke versie er staat en noemt die in het spoor. De versies op de gedeelde
rekenkern staan in
[`dmn/README.md`](https://github.com/open-regels/pa/blob/acc/dmn/README.md){target="_blank" rel="noopener"}.

## Goed om te weten over FEEL op Operaton

- **Een typefout in een functienaam is geen fout.** De uitkomst is `null`, zonder melding. Test dus elke
  expressie.
- **Ook recursie in een context geeft `null`.** Het model gebruikt die niet.
- **Gebruik `date(x).month`** en niet `month of`.
- **`<variable>` staat vóór `<informationRequirement>`** in het bestand. Anders weigert Operaton het.
- **De volgorde van de sleutels in een resultaat ligt niet vast.** Vergelijk resultaten als objecten.

## Hoe de API de gegevens verstuurt

Lijsten gaan als variabele van het type `Json`, met de lijst als tekst. Datums gaan als `String` in de
vorm `2026-08-31`. Een ontbrekend gegeven gaat als `null` en komt ook zo terug.
