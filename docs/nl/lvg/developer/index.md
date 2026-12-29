---
app: lvg
---

# Architectuur

LVG bestaat uit een React-frontend, een kleine API en één DMN-beslissing. Elk onderdeel heeft één
taak: **de API bepaalt wat een pagina mag tonen en aanbieden, de beslissing berekent het advies, de
pagina's presenteren.** Die verdeling volgt de voorwaarden van Logius voor inhoud in MijnOverheid:
geen bedrijfslogica in de frontend.

```mermaid
flowchart LR
  subgraph swa["Azure Static Web App"]
    frame["Nagebootst kader<br/>src/frame"] --> pages["Pagina's<br/>React, TypeScript"]
    pages -->|"/api/v1"| api["LVG API<br/>Azure Functions, Node 22"]
    api --> registers["Nagebootste registers"]
    api --> sandbox["Proefomgeving<br/>in het geheugen, per tabblad"]
  end
  api -->|"evalueren"| engine["Operaton<br/>bereken_isolatie_opties"]
  api -.->|"feedback, alleen acceptatie"| gitlab["GitLab"]
```

## Eén verzoek

1. De loader van een pagina vraagt bijvoorbeeld `GET /api/v1/woningen/w-7f3a/dakisolatie`. Hij
   stuurt `Accept-Language: nl` mee, de gekozen situatie in `X-LVG-Scenario`, en het nummer van het
   tabblad in `X-LVG-Sessie`.
2. De API leest het dak uit de nagebootste registers.
3. Hij evalueert `bereken_isolatie_opties` vier keer tegelijk op Operaton, één keer per doel.
4. Hij rondt de bedragen af, bepaalt welke acties de pagina mag aanbieden en zet het resultaat om
   naar [het contract](../reference/api.md).
5. De frontend controleert het antwoord met zijn kopie van het contract, en de pagina toont het. Na
   15 seconden zonder antwoord geeft hij het op.

Antwoordt Operaton niet, dan antwoordt de API toch met 200, met het advies als
`niet-beschikbaar` en een melding. Er is geen reserveberekening.

## Regels die de code bewaakt

| Regel | Hoe die wordt bewaakt |
| --- | --- |
| Geen bedrijfslogica in `src/` | Statussen, bedragen, teksten en de acties van een pagina (`acties`) komen van de API |
| Alleen `src/api/` doet verzoeken | ESLint weigert `fetch` op elke andere plek |
| Pagina's halen niets uit het kader | ESLint weigert dat; het kader kan uit een build worden weggelaten |
| Eerst het contract | Een veld staat met een voorbeeld in `api/openapi.yaml` voordat code het gebruikt. De tests van de API toetsen elk antwoord eraan |
| Strenge contentbeveiliging | Geen inline scripts of stijlen. De stijlen van LUX worden bij het bouwen in een stylesheet gezet |
| Geen adres van de rekenkern in de browser | De bundelcontrole weigert de adressen van Operaton, de lokale login en de instellingen van GitLab in de bestanden voor de browser |

## De repository

| Map | Wat erin staat |
| --- | --- |
| `src/` | De frontend: `api/`, `pages/`, `features/`, `components/` (op LUX), `frame/` en `lib/` |
| `api/` | Het contract, de router, de resources, de nagebootste registers, de proefomgeving en de client voor Operaton. Een eigen pakket |
| `dmn/` | De beslissing, `bereken_isolatie_opties.dmn` |
| `e2e/` | De doorlopen in een echte browser |
| `vite/` | Plugins voor Vite: de API tijdens het ontwikkelen, de stijlen van LUX, de headers, de voorbeeldkaarten |
| `scripts/` | De controles op afhankelijkheden en toeleveringsketen, de bundelcontrole en de scripts voor Operaton |
| `docs/` | De ontwerpen, de wireframes, het runbook en de stuklijsten (SBOM's) |
