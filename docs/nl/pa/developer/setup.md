---
app: pa
---

# PA lokaal draaien

## Wat u nodig hebt

- Node.js in de versie die in `.nvmrc` staat, met npm 11.10 of nieuwer;
- een lokale Operaton op `http://localhost:8081`, voor alle pagina's die rekenen;
- de backend van de Linked Data Explorer op `http://localhost:3001`, alleen om
  [de beslissingen te deployen](decisions.md).

Zonder Operaton start de app wel en werken de eerste stappen, maar krijgt u geen prognose.

## Starten

```bash
git clone https://github.com/open-regels/pa.git
cd pa
npm ci
npm ci --prefix api
bash scripts/deploy-dmn-local.sh   # de beslissingen, naar uw eigen Operaton
npm run dev
```

De app staat op `http://localhost:5173` en de API op `http://localhost:5173/api/v1/`. Eén opdracht start
ze allebei. Start opnieuw na een wijziging in `api/`.

Een lokale rekenkern volgt geen publicatie. De API zoekt daar naar de versie die in
`api/src/regels/opgenomen.js` staat. Haalt u nieuwe code op waarin de regels een nieuwe versie hebben,
draai dan `deploy-dmn-local.sh` opnieuw. Anders krijgt u geen prognose.

## Instellingen

Alles heeft een standaardwaarde die past bij de opzet hierboven. Wilt u iets anders, zet het dan in
`.env.local`. Dat bestand komt niet in Git. Deze instellingen gebruikt u het meest:

| Instelling | Standaard | Waarvoor |
| --- | --- | --- |
| `OPERATON_BASE_URL` | `http://localhost:8081/engine-rest` | Een andere rekenkern |
| `OPERATON_USER`, `OPERATON_PASSWORD` | de demo-login van Operaton | De login van een lokale rekenkern. Naar een andere stuurt PA hem nooit |
| `LDE_BASE_URL` | `http://localhost:3001/v1` | De dienst die de beslissingen valideert |

[Alle instellingen](../reference/configuration.md) staan in de naslag.

!!! note "Het feedbackformulier lokaal"

    Het formulier is zichtbaar, maar versturen geeft een fout zolang er geen GitLab-token is. Dat is de
    bedoeling. Zet `PA_OMGEVING` niet in `.env.local`: de doorlooptests van de stabiele build verwachten
    dat die ontbreekt.

## Een afhankelijkheid toevoegen

Gebruik `npm install` en pas de lockfile nooit met de hand aan. Versies van minder dan 14 dagen oud
worden geweigerd. Een nieuwe directe afhankelijkheid heeft een beoordeling nodig in
`dependency-register.json`, of in `api/dependency-register.json` als die voor de API is.
