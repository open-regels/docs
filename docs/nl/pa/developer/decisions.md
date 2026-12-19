---
app: pa
---

# De beslissingen wijzigen

Alle regels en cijfers staan in één bestand, `dmn/pa_prognose_2026.dmn`. De API roept daarin één
beslissing aan, `pa_prognose_2026`, en die roept de andere aan. [Wat elke beslissing
doet](../reference/decisions.md), staat in de naslag.

De regels hebben een versienummer, nu `2026.2`. PA rekent met de versie die als huidige is
**gepubliceerd**, niet met de nieuwste op de rekenkern. Een wijziging bestaat dus uit twee delen: de
nieuwe versie maken en testen, en die daarna publiceren.

## Een nieuwe versie maken

1. Wijzig het model en geef het het volgende nummer: in de version tag van `pa_prognose_2026` en in de
   `id` van de set met cijfers.
2. **Valideer het**: `npm run validate:dmn` stuurt het naar de Linked Data Explorer. Fouten houden een
   deployment tegen, waarschuwingen niet. Ook de modellen in `publications/` worden gecontroleerd.
3. **Deploy het naar uw eigen rekenkern**: `bash scripts/deploy-dmn-local.sh`. Het script valideert
   eerst en weigert elke andere rekenkern. Het deployt ook de eerdere versies uit `publications/`.
4. **Test het**: `npm run test:dmn`.
5. Is een uitkomst met opzet veranderd, [vernieuw dan de bewaarde
   sporen](testing.md#de-beslissingen-testen).
6. Geeft het model een nieuwe reden of actie? Zet de tekst erbij in `api/src/mock/teksten.js`. Een nieuw
   cijfer krijgt een `naam` in het model zelf.

## De versie publiceren

De eigenaar publiceert met de TTL App, de CPSV Editor. Die deployt het model naar de gedeelde rekenkern,
`operaton.open-regels.nl`, en publiceert de regels in TriplyDB, met de lijst van versies en bij elke
versie de deployment die erbij hoort.

- **Beide sites volgen dezelfde publicatie.** Een nieuwe versie geldt binnen vijf minuten op acceptatie en
  op de stabiele site, zonder release of herstart.
- **Alleen deployen verandert niets**, op geen van beide sites. `scripts/deploy-dmn-public.sh` is er alleen
  om een model op de gedeelde rekenkern te proberen.
- **De deployment van een gepubliceerde versie moet op de rekenkern blijven staan**, ook die van een
  eerdere versie. Zonder die deployment geeft de versie geen prognose.

Daarna krijgt de versie een map in `publications/` en een regel in `api/src/regels/opgenomen.js`, de lijst
die een lokale rekenkern gebruikt. `npm run test:api` controleert of die twee met elkaar kloppen. Alle
stappen staan in
[`publications/README.md`](https://github.com/open-regels/pa/blob/acc/publications/README.md){target="_blank" rel="noopener"}.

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
