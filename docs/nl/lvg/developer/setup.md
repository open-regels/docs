---
app: lvg
---

# LVG lokaal draaien

## Wat u nodig hebt

- Node.js 24.22.2, de versie in `.nvmrc`, met npm 11.10 of nieuwer. Oudere versies van npm negeren
  de regel dat een afhankelijkheid 14 dagen oud moet zijn.
- Een Operaton op `http://localhost:8081`, met de login `demo` en `demo`, voor het advies. Zonder
  Operaton staat het advies als niet beschikbaar, en werkt de rest gewoon.

## Starten

```bash
npm ci
npm ci --prefix api
npx playwright install chromium   # eenmalig, voor de doorlopen
bash scripts/deploy-dmn-local.sh  # zet de beslissing op de lokale Operaton
npm run dev
```

`npm run dev` controleert eerst of beide installaties bij hun lockfile passen, en stopt met de
opdracht die u moet draaien als dat niet zo is. De pagina's staan op
[http://localhost:5173/nl/wonen](http://localhost:5173/nl/wonen), en de API op
`http://localhost:5173/api/v1/`. Start de server opnieuw na een wijziging in `api/`.

`bash scripts/evaluate-dmn-local.sh` evalueert de vier doelen op de lokale Operaton en toont een
regel per doel. Het neemt de huidige R-waarde en de dakoppervlakte, `2.8` en `120` als u niets
anders opgeeft. Beide scripts weigeren elke andere rekenkern dan de lokale.

## Instellingen

Zet lokale instellingen in `.env.local`; dat bestand wordt nooit gecommit. De ontwikkelserver geeft
de instellingen die met `OPERATON_`, `LVG_` en `ALTCHA_` beginnen door aan de API, en zet de
scenario's aan.

Wilt u het feedbackformulier zien, voeg dan `VITE_FEEDBACK=aan`, `LVG_OMGEVING=lokaal` en een eigen
`ALTCHA_HMAC_KEY` toe, en start opnieuw. Versturen eindigt dan nog steeds in `Feedback is nu niet
beschikbaar` (503), en dat is zo bedoeld: de instellingen van GitLab bereiken de lokale API nooit,
dus er wordt niets geplaatst.

Wilt u de openbare rekenkern gebruiken, zet dan
`OPERATON_BASE_URL=https://operaton.open-regels.nl/engine-rest`. Die heeft geen login nodig. Alle
instellingen staan bij [Pagina's en instellingen](../reference/configuration.md).

## Een afhankelijkheid toevoegen

Een nieuwe directe afhankelijkheid moet in `dependency-register.json` staan, of voor de API in
`api/dependency-register.json`, en minstens 14 dagen oud zijn. Anders weigert een controle op elke
pull request hem. Zie [Deployment en beveiliging](deployment.md#beveiliging).
