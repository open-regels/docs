---
app: pa
---

# Testen

| Opdracht | Wat die controleert | Nodig |
| --- | --- | --- |
| `npm test` | De pagina's en componenten, met bij elke toestand een toegankelijkheidscontrole (axe) | – |
| `npm run test:api` | De API. Elk antwoord wordt met het contract vergeleken, en elke gepubliceerde versie van de regels met het model | – |
| `npm run validate:dmn` | De modellen in `dmn/` en `publications/` | De Linked Data Explorer |
| `npm run test:dmn` | De beslissingen, op een echte rekenkern | Operaton |
| `npm run test:e2e` | De hele route in Chromium, op desktop- en telefoonformaat | Operaton, Chromium |
| `npm run lint:contract` | `api/openapi.yaml` tegen de Nederlandse API Design Rules | – |
| `npm run lint`, `npm run typecheck`, `npm run check-format` | De code zelf | – |
| `npm run build`, daarna `npm run check-bundle` | Dat er geen adres of login van de rekenkern in de bestanden voor de browser staat | – |

`lint:contract` geeft één bekende waarschuwing, omdat het serveradres in het contract relatief is.

Installeer Chromium één keer met `npx playwright install chromium`. De doorlooptests starten hun eigen
servers op poort 4173 en 4174. Een `npm run dev` die al draait, blijft dus ongemoeid.

## De beslissingen testen

De tests deployen kopieën van het model onder eigen namen. Een ontwikkelserver op dezelfde rekenkern
blijft daardoor het echte model gebruiken. Een rekenkern die niet op uw eigen computer draait, weigeren
ze.

Getest worden de bedragen van de [voorbeeldpersoon](../guides/forecast.md), alle vier de situaties,
teruggaven en nul, en de status `BEREKEND`. Die laatste kan het echte model nog niet geven. Daarvoor is
er een kopie waarin de cijfers voor 2026 als bevestigd zijn gemarkeerd.

Elke uitkomst wordt ook berekend op een tweede rekenkern, `edge-rule-engine`, net als 300 gegenereerde
gevallen. De uitkomsten moeten precies gelijk zijn. Bij elk verschil faalt de test.

Bewaarde sporen worden bij elke run opnieuw doorgerekend. Verandert een wijziging in het model een
uitkomst, dan faalt die test. Was dat de bedoeling? Vernieuw dan de sporen en bekijk de verschillen:

```bash
cd api
UPDATE_TRACES=1 npx vitest run --config vitest.dmn.config.js test/dmn/replay.test.js
```

Draai daarna nog één keer `npm run test:dmn`.

## Zonder rekenkern

Doorlooptests die bedragen controleren, worden overgeslagen als Operaton niet antwoordt, met de reden
erbij. In de pipeline falen ze dan juist. Zo kunnen ze niet slagen door niet te draaien.

## Wanneer de controles draaien

- **Bij een push** controleert een hook de geïnstalleerde packages en draait die de linters en de tests
  van de frontend en de API.
- **Voor elke deployment** draait de pipeline alles, ook de beslissingen en de doorlooptests, op een
  Operaton 2.1.5 die alleen voor die run bestaat. De Linked Data Explorer, die ook alleen voor die run
  start, valideert eerst de modellen.
