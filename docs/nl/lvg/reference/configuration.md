---
app: lvg
---

# Pagina's en instellingen

## Pagina's

| Adres | Pagina |
| --- | --- |
| `/` | Leidt naar `/nl/wonen` |
| `/nl/wonen` | `Wonen` |
| `/nl/wonen/koopwoningen` | `Koopwoningen` |
| `/nl/wonen/koopwoningen/<id>` | Eén woning |
| `…/<id>/kadaster`, `…/<id>/woz`, `…/<id>/energielabel` | De gegevens van het Kadaster, de WOZ en het energielabel |
| `…/<id>/energielabel/dakisolatie` | Het advies |
| `…/dakisolatie/aannemer` | `Kies een aannemer` |
| `…/dakisolatie/toestemming?aannemer=<id>` | De toestemming. Zonder bekende aannemer terug naar de keuze |
| `…/dakisolatie/toestemming/<kenmerk>` | `Toestemming geregistreerd` |
| `/nl/toestemmingen`, `?tab=verlopen` | `Mijn toestemmingen` |
| `/nl/toestemmingen/<kenmerk>` | Eén toestemming |
| `…/<kenmerk>/intrekken`, `…/<kenmerk>/ingetrokken` | Intrekken, en de bevestiging |
| `/nl/wonen/beheer-gegevens…` | Het oude adres van `Toestemmingen`; leidt daarheen |
| `/nl/wonen/nog-niet-beschikbaar` | `Nog niet beschikbaar` |
| Elk ander adres | `Pagina niet gevonden` |

`?kader=uit` achter een adres toont de pagina zonder kader.

## Instellingen van de API

De instellingen blijven op de server. Op Azure zijn het app-instellingen van de Static Web App;
lokaal regels in `.env.local`.

| Instelling | Standaard | Wat ze doet |
| --- | --- | --- |
| `OPERATON_BASE_URL` | Lokaal `http://localhost:8081/engine-rest`. Op Azure geen | De rekenkern. Zonder rekenkern is het advies niet beschikbaar |
| `OPERATON_USER`, `OPERATON_PASSWORD` | `demo`, alleen voor de lokale rekenkern | De login van de rekenkern. De openbare heeft er geen nodig |
| `LVG_SCENARIOS` | Lokaal `on`. Op Azure uit | Met `on` kiest `X-LVG-Scenario` de situatie |
| `LVG_OMGEVING` | Geen | `acc` of `lokaal` zet de feedbackoperaties open. Het is ook het label van het werkitem |
| `ALTCHA_HMAC_KEY` | Geen | Ondertekent en controleert de puzzel van het feedbackformulier |
| `GITLAB_TOKEN`, `GITLAB_PROJECT_PATH` | Geen | Waar feedback heen gaat: het project `showcases/lvg` |
| `GITLAB_BASE_URL` | `https://git.open-regels.nl` | De GitLab-server |

Zonder instelling voor feedback antwoorden de feedbackoperaties met 503, en zonder `LVG_OMGEVING`
met 404.

## Instellingen van de build

| Instelling | Wat ze doet |
| --- | --- |
| `VITE_FEEDBACK` | `aan` zet het feedbackformulier in de build. `npm run build:feedback` stelt het in |
| `VITE_SITE_URL` | Het adres van de site: het voorvoegsel `ACC · ` en de voorbeeldkaart volgen daaruit |
| `VITE_FRAME` | `off` bouwt de pagina's zonder kader |
| `VITE_BUILD_SHA`, `VITE_BUILD_RUN` | De commit en het nummer van de run in de balk. Zonder deze staat er `local build` |

[Wat elke site instelt](../developer/deployment.md#wat-er-per-site-verschilt) staat bij deployment.

## Instellingen van de scripts

`scripts/deploy-dmn-local.sh` en `scripts/evaluate-dmn-local.sh` gebruiken ook `OPERATON_BASE_URL`,
`OPERATON_USER` en `OPERATON_PASSWORD`, en weigeren elke andere rekenkern dan die op
`localhost:8081`.
