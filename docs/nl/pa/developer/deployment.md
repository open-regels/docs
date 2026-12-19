---
app: pa
---

# Deployment en beveiliging

## De sites

| Site | Branch | Workflow |
| --- | --- | --- |
| `acc.pa.open-regels.nl` | `acc` | `azure-pa-acc.yml` |
| `pa.open-regels.nl` | `main` | `azure-pa-stable.yml` |

Elke site is een eigen Azure Static Web App, met de API als managed functions. Elke wijziging gaat via
een pull request: eerst naar `acc`, en voor een release van `acc` naar `main`. Een pull request krijgt
een preview op een adres van Azure.

Een wijziging in alleen de documentatie start geen deployment. De build op een site kan dus ouder zijn
dan de nieuwste commit. In de gele balk staan de versie, de commit en het nummer van de run.

## Een release

1. Zet de versie in `package.json` en `package-lock.json`, in de vorm `JJJJ.MM.patch`.
2. Maak de overzichten van alle onderdelen (SBOM's): `npm run sbom`.
3. Zet in het logboek in `docs/runbook.md` wat er is veranderd.
4. Merge dat naar `acc` en controleer de acceptatiesite.
5. Heeft de stabiele site een nieuwe instelling nodig? Voeg die eerst toe. Merge daarna `acc` naar `main`
   en controleer de stabiele site.

De opdracht `/bump-release` voor Claude Code
([`bump-release.md`](https://github.com/open-regels/pa/blob/acc/.claude/commands/bump-release.md){target="_blank" rel="noopener"})
loopt deze stappen door.

[Een nieuwe versie van de regels](decisions.md#de-versie-publiceren) is geen release. Beide sites volgen
dezelfde publicatie en krijgen die versie dus tegelijk.

De API heeft een eigen versie, die bij [het contract](../reference/api.md#versies) hoort.

## Wat er per site verschilt

| | Acceptatie | Stabiel |
| --- | --- | --- |
| Scenariokeuze | Aan, in de build en in de API | Uit. De API negeert een gekozen scenario |
| Feedbackformulier | Aan | Zit niet in de bestanden voor de browser, en de API geeft een 404 |

## Beveiliging

- **De browser praat alleen met de eigen site.** Meer staat het beveiligingsbeleid (CSP) niet toe. Alleen
  de API roept Operaton, TriplyDB en GitLab aan. De build faalt als er een adres of login van de rekenkern in de
  bestanden voor de browser staat.
- **In de logs staat de naam of status van een fout**, nooit de melding zelf. Daar kan in staan wat iemand
  heeft ingevuld.
- **Het feedbackformulier** laat de browser een puzzel oplossen (ALTCHA), accepteert elke oplossing één
  keer en beperkt het aantal meldingen per adres. Ontbreekt er een instelling, dan is het formulier dicht.
- **Afhankelijkheden** liggen vast, zijn bij een wijziging minstens 14 dagen oud en worden beoordeeld
  voordat ze erbij komen. Een uitzondering op de 14 dagen wordt met de reden vastgelegd. De workflows worden gescand met zizmor en de code met Semgrep. Meer staat in
  [`SECURITY-PIPELINE.md`](https://github.com/open-regels/pa/blob/acc/SECURITY-PIPELINE.md){target="_blank" rel="noopener"}.
