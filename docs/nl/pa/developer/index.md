---
app: pa
---

# Architectuur

PA bestaat uit een frontend in React, een kleine API en een set DMN-beslissingen. Elk deel heeft één
taak: **de beslissingen beslissen, de API verzamelt en vertaalt, de pagina's tonen.**

```mermaid
flowchart LR
  subgraph swa["Azure Static Web App"]
    pages["Pagina's<br/>React, TypeScript"] -->|"/api/v1"| api["PA API<br/>Azure Functions, Node 22"]
    api --> sources["Nagebootste bronnen"]
    api --> sandbox["Sandbox<br/>in het geheugen, per tabblad"]
  end
  api -->|"welke versie geldt"| rules["TriplyDB<br/>gepubliceerde versies van de regels"]
  api -->|"evalueren"| engine["Operaton<br/>pa_prognose_2026"]
  api -.->|"feedback, alleen acceptatie"| gitlab["GitLab"]
```

## Eén prognose

1. Een pagina vraagt `GET /api/v1/prognoses/2026` op, met het nummer van het tabblad in `X-PA-Sessie`.
2. De API verzamelt de gegevens van de nagebootste bronnen en voegt toe wat in dat tabblad is
   ingevuld.
3. De API zoekt op welke versie van de regels als huidige is gepubliceerd. Die lijst komt uit TriplyDB en
   wordt vijf minuten gebruikt.
4. De API laat Operaton de beslissing `pa_prognose_2026` één keer uitvoeren, in precies die versie.
5. De API zet het resultaat om naar het [contract](../reference/api.md) en voegt de teksten toe, met
   het spoor: elk gebruikt gegeven, elke regel en elk cijfer.
6. De pagina toont het. Zelf rekent de pagina niets uit.

Stap 1 en 3 van de app gebruiken dezelfde beslissing voor hun uitleg. Ze werken ook als Operaton niet
antwoordt, maar dan zonder die uitleg. De prognose zelf geeft dan een 503. Een alternatieve berekening
is er bewust niet. Antwoordt TriplyDB niet, dan blijft PA de laatst gelezen lijst gebruiken, hooguit 24
uur lang. Zonder lijst is er ook geen prognose.

## Regels waar de code zich aan houdt

| Regel | Wat het betekent |
| --- | --- |
| Geen bedrijfslogica in `src/` | Geen tarieven, grenzen, afronding of keuze van acties in de frontend |
| De DMN beslist | De API voegt geen eigen regel toe en rondt niet opnieuw af |
| De gepubliceerde versie telt | PA rekent nooit met "de nieuwste" versie op de rekenkern |
| Eerst het contract | Een veld staat met een voorbeeld in `api/openapi.yaml` voordat de code het gebruikt |
| Ontbreken is nooit nul | Een ontbrekend gegeven blijft `null` en verlaagt de status |
| Eén plek per taak | Alleen `src/api/` doet verzoeken, en alleen `api/` praat met Operaton |
| Privacy | Geen BSN in de voorbeeldgegevens, en niets persoonlijks in URL's, logs of de opslag van de browser |
| Strikt beveiligingsbeleid (CSP) | Geen inline scripts en geen `style`-attributen |

## De repository

| Map | Wat erin staat |
| --- | --- |
| `src/` | De frontend: `api/`, `pages/`, `features/`, `components/`, `shell/` (het kader en de gele balk) en `lib/` |
| `api/` | Het contract, de afhandeling van verzoeken, de nagebootste bronnen, de sandbox en de client voor Operaton. Een eigen package |
| `dmn/` | De beslissingen en de cijfers voor 2026 |
| `publications/` | Elke gepubliceerde versie van de regels: het model en de publicatie |
| `e2e/` | De doorlooptests in een echte browser |
| `vite/` | Plugins voor Vite. Een daarvan draait de API mee tijdens het ontwikkelen |
| `scripts/` | Het valideren en deployen van de DMN, en de controles op afhankelijkheden |

De frontend gebruikt React 18, React Router 7, Vite, zod en het LUX-designsysteem. De API is in
JavaScript geschreven, de frontend in strikt TypeScript. Veldnamen in de API zijn Nederlands. De
teksten die van de API komen, staan in `api/src/mock/teksten.js`.
