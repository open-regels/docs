---
app: lvg
---

# Testen

| Opdracht | Wat er wordt getest |
| --- | --- |
| `npm test` | De frontend met Vitest, in jsdom, met axe voor toegankelijkheid: 32 testbestanden |
| `npm run test:api` | De API met Vitest, elk antwoord getoetst aan het contract: 23 testbestanden |
| `npm run test:e2e` | Een build met het feedbackformulier, en dan de doorlopen in Chromium |
| `npm run test:scripts` | De controles in `scripts/` |
| `npm run lint` | ESLint, zonder waarschuwingen |
| `npm run typecheck` | TypeScript, streng, voor de pagina's en de doorlopen |
| `npm run lint:contract` | Het contract tegen de API Design Rules, met Spectral |
| `npm run check-format` | Prettier |
| `npm run check-bundle` | Geen adres van de rekenkern, lokale login of instelling van GitLab in `dist/`, en geen feedbackformulier in een build zonder |

## De doorlopen

Playwright draait elke doorloop twee keer, op een desktop en op een telefoon, tegen `vite preview`
met de echte API. In de pijplijn komt het advies van de openbare Operaton, lokaal van uw eigen. Een
doorloop faalt bij elke overtreding van de contentbeveiliging.

| Doorloop | Wat erin zit |
| --- | --- |
| `koopwoningen` | De kaarten van `Wonen`, en de drie situaties: geen woning, één, drie |
| `woning` | Een woning en de drie pagina's met details, het advies van elke woning, het verlopen label |
| `dakisolatie` | Van de woning naar het advies, en het advies als het niet berekend kan worden |
| `toestemming` | Toestemming geven met alleen het toetsenbord, weigeren, en de opmaak op een telefoon |
| `toestemmingen` | Het overzicht, de tabbladen, intrekken, het AVG-kader, het bestand, en een proefomgeving per tabblad |
| `frame` | De balk, de paginatitel, geen pagina breder dan het scherm, en `?kader=uit` |
| `feedback` | Geen knop in de stabiele build; het formulier in de build voor acceptatie |
| `social` | De voorbeeldkaart |

## Wanneer de controles draaien

- **Bij een commit:** Prettier en ESLint op de gewijzigde bestanden.
- **Bij een push:** de controle op de installatie, `lint`, `typecheck`, `npm test`, `test:api`,
  `lint:contract` en `check-format`. Niet de build, de bundelcontrole of de doorlopen.
- **Bij een pull request naar `acc`:** al het bovenstaande, de build met de bundelcontrole, en de
  doorlopen op de build die wordt uitgerold. Daarnaast de audit van de toeleveringsketen, de
  beoordeling van de lockfiles en een scan met Semgrep. Een pull request met alleen documentatie
  slaat de build over.

`npm run test:scripts` draait in geen enkele workflow en geen hook
([open-regels/lvg#84](https://github.com/open-regels/lvg/issues/84){target="_blank" rel="noopener"}).
