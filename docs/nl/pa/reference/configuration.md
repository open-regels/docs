---
app: pa
---

# Pagina's en instellingen

## Pagina's

| Adres | Pagina | Stap |
| --- | --- | --- |
| `/` | Start | – |
| `/situatie` | Persoonlijke situatie | 1 |
| `/inkomsten` | Inkomstenbronnen | 2 |
| `/inkomsten/toevoegen` | Een lijfrente toevoegen | 2 |
| `/loonheffingskorting` | De korting per instantie | 3 |
| `/loonheffingskorting/:bronId` | De korting bij één instantie opgeven | 3 |
| `/inkomen` | Verwacht inkomen | 4 |
| `/prognose` | Prognose | 5 |
| `/uitleg` | Uitleg | 6 |
| `/uitleg/gegevens-en-regels` | De gegevens en de regels | 6 |
| `/uitleg/regelversies` | De versies van de regels. `?vergelijk=` is de versie waarmee u vergelijkt | 6 |
| `/scenarios` | Mogelijkheden naast elkaar. `?instantie=` is de gekozen instantie voor mogelijkheid B | 7 |
| `/volgende-stap` | Wat iemand nu kan doen | 8 |
| `/account` | `Mijn account`: wat de proefomgeving is en wat die bewaart | – |

## Instellingen van de API

Lokaal komen ze uit `.env.local`, op de sites uit de instellingen van de Static Web App.

| Instelling | Standaard | Wat die doet |
| --- | --- | --- |
| `OPERATON_BASE_URL` | `http://localhost:8081/engine-rest` | Het adres van de rekenkern |
| `OPERATON_USER`, `OPERATON_PASSWORD` | `demo`, `demo` | De login, alleen voor een rekenkern op uw eigen computer. Een andere krijgt geen login |
| `REGELVERSIES_SPARQL_URL` | geen | Het `https`-adres waar de gepubliceerde versies van de regels staan. Zonder dit adres is er geen prognose, behalve met een lokale rekenkern. Die gebruikt het niet |
| `PA_SCENARIOS` | lokaal `on` | Met `on` kiest `X-PA-Scenario` een voorbeeldsituatie |
| `PA_OMGEVING` | lokaal `lokaal` | `acc` of `lokaal` zet de operaties voor feedback aan. Bij iets anders, ook bij niets, staan ze uit |
| `ALTCHA_HMAC_KEY` | lokaal een ontwikkelsleutel | Ondertekent de puzzel in het feedbackformulier. Geheim |
| `GITLAB_TOKEN` | geen | Het token waarmee het werkitem wordt gemaakt. Geheim |
| `GITLAB_PROJECT_PATH` | geen | Het project waar de werkitems in komen |
| `GITLAB_BASE_URL` | `https://git.open-regels.nl` | De GitLab-server |

## Instellingen van de build

| Instelling | Wat die doet |
| --- | --- |
| `VITE_SCENARIOS` | Met `aan` is de scenariokeuze zichtbaar. Bij `npm run dev` staat die standaard aan |
| `VITE_FEEDBACK` | Met `aan` zit het feedbackformulier in de build. Bij `npm run dev` staat dat standaard aan |
| `VITE_SITE_URL` | Het adres van de site, voor de titel van het tabblad en het voorbeeld bij een gedeelde link |
| `VITE_BUILD_SHA`, `VITE_BUILD_RUN` | De commit en het nummer van de run in de gele balk. Zonder die twee staat er `lokale build` |

## Instellingen van de scripts

| Instelling | Standaard | Wat die doet |
| --- | --- | --- |
| `LDE_BASE_URL` | `http://localhost:3001/v1` | De Linked Data Explorer, die de beslissingen valideert |
| `OPERATON_PUBLIC_USERNAME`, `OPERATON_PUBLIC_PASSWORD` | geen | De login voor een deployment naar de gedeelde rekenkern |
