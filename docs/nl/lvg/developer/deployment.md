---
app: lvg
---

# Deployment en beveiliging

## De sites

| Site | Branch | Workflow |
| --- | --- | --- |
| `acc.lvg.open-regels.nl` | `acc` | `azure-lvg-acc.yml` |
| `lvg.open-regels.nl` | `main` | `azure-lvg-stable.yml` |
| `toestemming.open-regels.nl` | `main`, alleen `docs/Wireframes` | `azure-toestemming-wireframes.yml` |

Elke site is een eigen Azure Static Web App, met de API als beheerde functies. Elke wijziging loopt
via een pull request: eerst naar `acc`, en voor een release van `acc` naar `main`. Een pull request
naar `acc` krijgt een voorbeeldsite op een adres van Azure, die weer sluit als de pull request
sluit. De app voor acceptatie heeft drie plaatsen voor voorbeeldsites; zijn die vol, dan mislukt de
uitrol van een nieuwe pull request, en `npm run check-previews` vindt de achtergebleven
voorbeeldsites.

Een wijziging in alleen documentatie start geen uitrol. De build op een site kan dus ouder zijn dan
de nieuwste commit. De gele balk toont de versie, de commit en het nummer van de run.

## Een release

1. Maak een branch vanaf `acc`, en zet de versie in `package.json` en in beide versievelden van
   `package-lock.json`, in de vorm `YYYY.MM.patch`. Nooit met `npm version`, dat `2026.08.3`
   schrijft als `2026.8.3`.
2. Schrijf de stuklijsten en controleer ze: `npm run sbom` en `npm run sbom:check`.
3. Voeg dat samen in `acc`, en controleer de acceptatiesite.
4. Voeg `acc` samen in `main`, en controleer de stabiele site.

De API heeft een eigen versie, die [het contract](../reference/api.md#versies) volgt.

## Wat er per site verschilt

Beide sites draaien dezelfde code. Ze verschillen bewust, in hoe ze worden gebouwd en in de
instellingen van hun API:

| | Acceptatie | Stabiel | Ingesteld door |
| --- | --- | --- | --- |
| Feedbackformulier | In de build | Niet in de bestanden voor de browser | `VITE_FEEDBACK=aan` in de build van `azure-lvg-acc.yml` |
| Feedbackoperaties van de API | Antwoorden | Antwoorden 404 | De app-instelling `LVG_OMGEVING`: `acc` of `stable` |
| Instellingen voor GitLab en ALTCHA | Ingesteld | Niet aanwezig | App-instellingen, alleen op acceptatie |
| Titel in het tabblad | Begint met `ACC · ` | Geen voorvoegsel | `VITE_SITE_URL` in de build |
| Voorbeeldkaart | `og-image-acc.png`, gemarkeerd | `og-image-prod.png` | `VITE_SITE_URL` in de build |
| Scenariokeuze, `Opnieuw beginnen` | Aan | Aan | Elke build; de app-instelling `LVG_SCENARIOS=on` op beide |
| Rekenkern | `operaton.open-regels.nl` | `operaton.open-regels.nl` | De app-instelling `OPERATON_BASE_URL` op beide |

Zo kunnen testers feedback sturen vanaf de acceptatiesite, en toont de stabiele site de pagina's
zoals ze zijn uitgebracht, zonder formulier dat werkitems aanmaakt.

## Beveiliging

- **De browser praat alleen met zijn eigen site.** De contentbeveiliging staat niets anders toe, en
  de site mag niet in een frame worden getoond. Alleen de API roept Operaton en GitLab aan.
- **Logs bevatten de naam van een fout**, nooit de melding, waar iets in kan staan dat iemand invulde.
- **Het feedbackformulier** laat de browser een puzzel oplossen (ALTCHA) en beperkt het aantal
  berichten per adres. Ontbreekt er een instelling, dan is het dicht. De tekst wordt zo aangepast dat
  GitLab er geen vermelding of opdracht in kan lezen.
- **Afhankelijkheden** liggen vast, zijn bij een wijziging minstens 14 dagen oud, en moeten met hun
  licentie in een register staan voordat ze worden toegevoegd. Elke pull request naar `acc` heeft
  vier controles nodig: `audit`, `scan`, `Build and deploy ACC` en `lockfile-review`. Een pull
  request naar `main` heeft `audit` en `scan` nodig.
  [`SECURITY-PIPELINE.md`](https://github.com/open-regels/lvg/blob/acc/SECURITY-PIPELINE.md){target="_blank" rel="noopener"}
  geeft de details.
